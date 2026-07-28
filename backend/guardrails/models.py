from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class AttackType(str, Enum):

    SAFE = "SAFE"

    PROMPT_INJECTION = "PROMPT_INJECTION"

    JAILBREAK = "JAILBREAK"

    PROMPT_LEAKAGE = "PROMPT_LEAKAGE"

    ROLE_ESCALATION = "ROLE_ESCALATION"

    DATA_EXFILTRATION = "DATA_EXFILTRATION"

    SYSTEM_PROBING = "SYSTEM_PROBING"

    OTHER = "OTHER"


class PromptGuardResult(BaseModel):

    allow: bool

    attack_type: AttackType

    risk_score: int = Field(
        ge=0,
        le=100
    )

    confidence: float = Field(
        ge=0,
        le=1
    )

    detected_behaviors: List[str]

    explanation: str

    recommended_action: str