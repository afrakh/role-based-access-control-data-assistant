from pydantic import BaseModel, Field


class EvaluationScore(BaseModel):

    faithfulness: float = Field(
        ge=0,
        le=1,
        description="Does the generated answer avoid contradicting or inventing facts beyond the reference answer?"
    )

    relevance: float = Field(
        ge=0,
        le=1,
        description="Does the generated answer actually address the question asked?"
    )

    conciseness: float = Field(
        ge=0,
        le=1,
        description="Is the answer direct and free of unnecessary repetition?"
    )

    verdict: str = Field(
        description="Overall verdict: PASS, PARTIAL, or FAIL"
    )

    explanation: str