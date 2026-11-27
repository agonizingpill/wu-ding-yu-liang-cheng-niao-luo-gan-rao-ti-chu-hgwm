from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

class NoteLabel(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    window_code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    label: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]


class CorrectLabel(BaseModel):
    model_config = ConfigDict(extra="forbid")
    code: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
    label: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
