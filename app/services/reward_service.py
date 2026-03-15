import uuid
import random
import logging

logger = logging.getLogger("reward_engine")
from app.config.policy_loader import load_policy
from app.utils.idempotency import (
    generate_key,
    get_existing_response,
    save_response
)
from app.persona.persona_service import (
    get_user_persona,
    get_persona_multiplier
)
from app.utils.cac_tracker import (
    get_current_cac,
    add_cac
)


def select_reward_type(policy):

    weights = policy["reward_weights"]

    reward_types = list(weights.keys())
    probabilities = list(weights.values())

    chosen_reward = random.choices(
        reward_types,
        weights=probabilities,
        k=1
    )[0]

    return chosen_reward

async def decide_reward(request):

    # Generate idempotency key
    key = generate_key(
        request.txn_id,
        request.user_id,
        request.merchant_id
    )

    # Check if response already exists
    existing_response = get_existing_response(key)

    if existing_response:
        logger.info(f"Idempotent request detected for txn_id={request.txn_id}") 
        return existing_response

    # Load reward policy
    policy = load_policy()
    logger.info(f"Policy version {policy['policy_version']} loaded")

    daily_cac_cap = policy["daily_cac_cap"]
    xp_per_rupee = policy["xp_per_rupee"]
    max_xp_per_txn = policy["max_xp_per_txn"]

    # -------- Persona logic --------

    # For now we simulate transaction count
    # Later we can move this to cache / DB
    user_txn_count = 1

    persona = get_user_persona(user_txn_count)

    multiplier = get_persona_multiplier(persona, policy)
    logger.info(f"User {request.user_id} persona determined as {persona}")

    # -------- XP Calculation --------

    xp = int(request.amount * xp_per_rupee * multiplier)

    if xp > max_xp_per_txn:
        xp = max_xp_per_txn

    reason_codes = [f"persona:{persona}"]

    reward_type = select_reward_type(policy)

    reason_codes.append(f"reward_type:{reward_type}")

    current_cac = get_current_cac(request.user_id)

    # Assume checkout/gold reward cost = 10
    reward_cost = 10 if reward_type != "XP" else 0

    if current_cac + reward_cost > daily_cac_cap:
        reward_type = "XP"
        reason_codes.append("cac_cap_exceeded")
    else:
        add_cac(request.user_id, reward_cost)
    # -------- Generate response --------

    decision_id = str(uuid.uuid4())
    reward_value = xp if reward_type == "XP" else 1
    
    response = {
        "decision_id": decision_id,
        "policy_version": policy["policy_version"],
        "reward_type": reward_type,
        "reward_value": reward_value,
        "xp": xp,
        "reason_codes": [
            f"persona:{persona}",
            f"reward_type:{reward_type}"
        ],
        "meta": {
            "multiplier": multiplier
        }
    }

    logger.info(
    f"Reward decision for txn={request.txn_id} "
    f"type={reward_type} xp={xp}")

    # Save response for idempotency
    save_response(key, response)

    return response