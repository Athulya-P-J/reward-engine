def get_user_persona(user_txn_count: int) -> str:
    """
    Decide persona based on number of transactions.
    """

    if user_txn_count <= 1:
        return "NEW"

    elif user_txn_count <= 5:
        return "RETURNING"

    else:
        return "POWER"
    
def get_persona_multiplier(persona: str, policy: dict) -> float:
    """
    Get multiplier from policy.json
    """

    return policy["persona_multiplier"].get(persona, 1.0)
