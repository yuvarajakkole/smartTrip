from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    role: str  # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    session_id: str
    message: str
    history: Optional[List[Message]] = []

class ChatResponse(BaseModel):
    session_id: str
    response: str
    sources: Optional[List[str]] = []

class IngestRequest(BaseModel):
    documents: List[str]
    metadatas: Optional[List[dict]] = None
