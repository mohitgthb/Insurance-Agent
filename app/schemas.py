from pydantic import (
    BaseModel,
    ConfigDict,
    Field
)

class IncomingSMS(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
    )

    message_sid: str = Field(
        min_length=1,
        max_length=100,
        pattern=r"^[a-zA-Z0-9_-]+$"
    )

    phone_number: str = Field(
        pattern=r"^\+[1-9][0-9]{7,14}$"
    )

    body: str = Field(
        min_length=1,
        max_length=1600
    )