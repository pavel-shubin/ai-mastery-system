from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class PromptCreate(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    content: str = Field(min_length=1, max_length=30000)
    category: str = Field(default="General", max_length=80)

class PromptUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=160)
    content: str | None = Field(default=None, min_length=1, max_length=30000)
    category: str | None = Field(default=None, max_length=80)

class PromptRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    content: str
    category: str
    created_at: datetime
    updated_at: datetime
