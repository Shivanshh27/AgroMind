from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class ChatMessage(BaseModel):
    role: str = Field(..., description="Role of the sender: 'user', 'assistant', or 'system'")
    content: str = Field(..., description="Message text content")

class FarmContext(BaseModel):
    farm_name: Optional[str] = "Green Valley Farm"
    location: Optional[str] = "Bhopal, Madhya Pradesh"
    soil_type: Optional[str] = "Black / Loamy"
    nitrogen: Optional[float] = None
    phosphorus: Optional[float] = None
    potassium: Optional[float] = None
    soil_ph: Optional[float] = None
    active_crop: Optional[str] = None

class WeatherContext(BaseModel):
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    rainfall: Optional[float] = None
    condition: Optional[str] = None
    city: Optional[str] = "Bhopal"

class ChatRequest(BaseModel):
    message: str = Field(..., description="The user's query or question")
    farm_context: Optional[FarmContext] = None
    weather_context: Optional[WeatherContext] = None
    history: Optional[List[ChatMessage]] = Field(default_factory=list, description="Recent conversation history")

class ChatResponse(BaseModel):
    reply: str
    status: str = "success"
    model_used: str = "LangChain Groq LLM"
    context_injected: bool = True
