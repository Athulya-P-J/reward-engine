from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict


class RewardRequest(BaseModel):
    txn_id: str
    user_id: str
    merchant_id: str
    amount: float
    txn_type: str
    ts: datetime


class RewardResponse(BaseModel):
    decision_id: str
    policy_version: str
    reward_type: str
    reward_value: float
    xp: int
    reason_codes: List[str]
    meta: Dict
    