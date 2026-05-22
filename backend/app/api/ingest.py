from fastapi import APIRouter
from app.models.schemas import IngestRequest
from app.services import rag_service

router = APIRouter()

@router.post("/ingest")
async def ingest(request: IngestRequest):
    count = rag_service.ingest_documents(request.documents, request.metadatas)
    return {"ingested": count, "status": "success"}
