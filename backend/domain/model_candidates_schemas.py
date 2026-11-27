from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, FiniteFloat, StringConstraints

class TrainCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    gauge: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    held_out: int = Field(default=12, ge=2, le=24)
    quantile: FiniteFloat = Field(default=.95, gt=0, lt=1)
    random_state: int = Field(default=24, ge=0)


class RegisterCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    token: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
