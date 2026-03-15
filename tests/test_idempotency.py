from app.services.reward_service import decide_reward
from app.models.schemas import RewardRequest
import pytest


@pytest.mark.asyncio
async def test_idempotent_request():

    request = RewardRequest(
        txn_id="TXN_IDEMPOTENT",
        user_id="USER001",
        merchant_id="MERCHANT01",
        amount=200,
        txn_type="PURCHASE",
        ts="2026-03-15T10:00:00Z"
    )

    first_response = await decide_reward(request)
    second_response = await decide_reward(request)

    assert first_response["decision_id"] == second_response["decision_id"]