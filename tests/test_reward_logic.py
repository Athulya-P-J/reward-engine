from app.services.reward_service import decide_reward
from app.models.schemas import RewardRequest
import pytest


@pytest.mark.asyncio
async def test_reward_decision_xp():

    request = RewardRequest(
        txn_id="TXN_TEST_1",
        user_id="USER_TEST",
        merchant_id="MERCHANT01",
        amount=100,
        txn_type="PURCHASE",
        ts="2026-03-15T10:00:00Z"
    )

    result = await decide_reward(request)

    assert result["reward_type"] in ["XP", "CHECKOUT"]
    assert result["xp"] >= 0
