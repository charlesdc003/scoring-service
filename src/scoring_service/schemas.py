from enum import Enum
from pydantic import BaseModel, Field


class CustomerTier(str, Enum):
    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


class PriorityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TicketRequest(BaseModel):
    ticket_id: str
    customer_tier: CustomerTier
    subject: str = Field(min_length=3, max_length=200)
    message: str = Field(min_length=10, max_length=5000)


class TicketScore(BaseModel):
    ticket_id: str
    priority_level: PriorityLevel
    score: float = Field(ge=0.0, le=1.0)
    reasoning: str