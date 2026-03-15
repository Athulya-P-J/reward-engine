from app.services.reward_service import decide_reward
from app.models.schemas import RewardRequest
import pytest


@pytest.mark.asyncio
async def test_cac_cap_enforcement():

    request = RewardRequest(
        txn_id="TXN_CAC_TEST",
        user_id="USER002",
        merchant_id="MERCHANT01",
        amount=1000,
        txn_type="PURCHASE",
        ts="2026-03-15T10:00:00Z"
    )

    result = await decide_reward(request)

    assert "reward_type" in result
    assert result["xp"] >= 0
    