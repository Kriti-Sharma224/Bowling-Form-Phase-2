from pydantic import BaseModel
from typing import List, Optional


class BallEvent(BaseModel):
    bowler_id: str
    over_number: int
    runs_off_bat: int
    extras: int
    is_legal_delivery: bool
    is_wicket: bool


class BowlingFormInput(BaseModel):
    bowler_id: str
    events: List[BallEvent]