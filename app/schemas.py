from pydantic import BaseModel, Field
from typing import Optional


class AskRequest(BaseModel):
    prompt: str = Field(..., description="User's question or command")
    session_id: Optional[str] = Field(
        None,
        description="Optional session ID for future conversation tracking"
    )


class AskResponse(BaseModel):
    reply: str
    model: str
