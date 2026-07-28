from typing import List
from pydantic import BaseModel, Field


class GroundednessResult(BaseModel):

    grounded: bool = Field(
        description="True if the answer is fully supported by the retrieved context."
    )

    confidence: float = Field(
        ge=0,
        le=1
    )

    unsupported_claims: List[str] = Field(
        description="Claims in the answer that are not supported by the context."
    )

    explanation: str

    recommended_action: str