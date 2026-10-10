from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generate_agricultural_advice

router = APIRouter()

@router.post("/message", response_model=ChatResponse)
async def chat_message(req: ChatRequest):
    """
    Agricultural AI Chatbot endpoint powered by LangChain + Groq LPUs.
    Injects dynamic real-time farm soil metrics and weather context into conversation.
    """
    try:
        response_data = await generate_agricultural_advice(req)
        return ChatResponse(
            reply=response_data["reply"],
            status=response_data["status"],
            model_used=response_data["model_used"],
            context_injected=response_data["context_injected"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
