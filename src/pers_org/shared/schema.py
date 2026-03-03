from datetime import datetime

from pydantic import BaseModel


class UpdatedBy(BaseModel):
    uri: str
    description: str


class SystemFields(BaseModel):
    updated_at: datetime | None = None
    updated_by: UpdatedBy
