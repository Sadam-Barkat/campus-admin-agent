# backend/routes/chat.py

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from db.session import get_db
from auth.dependencies import get_current_principal
from schemas.chat import ChatRequest
from agent.agent import stream_agent_async

router = APIRouter(prefix="/chat", tags=["chat"])

# Streaming-only chat (SSE)
@router.post("/")
async def chat_stream(
    request: ChatRequest,
    db: Session = Depends(get_db),
    principal=Depends(get_current_principal)
):
    async def event_generator():
        async for token in stream_agent_async(user_id=principal.id, message=request.message):
            # Emit tokens as SSE-compliant messages
            yield f"data: {token}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")
