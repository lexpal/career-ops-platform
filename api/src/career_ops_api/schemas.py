from datetime import datetime

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import field_validator


class HealthResponse(BaseModel):
    status: str
    service: str


class DatabaseHealthResponse(BaseModel):
    status: str
    database: str


class ApplicationCreate(BaseModel):
    company: str
    role: str
    url: str | None = None
    status: str

    @field_validator("company", "role", "status")
    @classmethod
    def required_text_must_not_be_blank(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("must not be blank")
        return stripped

    @field_validator("url")
    @classmethod
    def optional_url_may_be_blank(cls, value: str | None) -> str | None:
        if value is None:
            return None

        stripped = value.strip()
        return stripped or None


class ApplicationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company: str
    role: str
    url: str | None
    status: str
    created_at: datetime
    updated_at: datetime
