from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.services import rag_service

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        response, sources = await rag_service.chat(request.session_id, request.message)
        return ChatResponse(session_id=request.session_id, response=response, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sessions/{session_id}")
async def get_session(session_id: str):
    chain = rag_service._sessions.get(session_id)
    if not chain:
        raise HTTPException(status_code=404, detail="Session not found")
    history = chain.memory.chat_memory.messages
    return {"session_id": session_id, "turn_count": len(history) // 2}
