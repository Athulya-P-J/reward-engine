from fastapi import APIRouter
from app.models.schemas import RewardRequest, RewardResponse
from app.services.reward_service import decide_reward

router = APIRouter()

@router.post("/reward/decide", response_model=RewardResponse)
async def reward_decision(request: RewardRequest):
    result = await decide_reward(request)
    return result
