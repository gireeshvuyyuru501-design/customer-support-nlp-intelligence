from pydantic import BaseModel
from typing import List


class MessageRequest(BaseModel):
    message: str


class NLPResponse(BaseModel):
    sentiment: str
    intent: str
    urgency: str
    keywords: List[str]
    recommended_team: str