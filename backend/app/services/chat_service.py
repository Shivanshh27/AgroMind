import os
from typing import List, Optional
from app.config import settings
from app.schemas.chat import ChatRequest, ChatMessage

SYSTEM_TEMPLATE = """You are AgroMind AI, an elite agricultural advisor and precision farming expert.
Your mission is to provide scientifically accurate, practical, and farmer-friendly advice tailored directly to the specific soil chemistry and live weather conditions provided below.

=== REAL-TIME FARM PROFILE ===
- Farm Name: {farm_name}
- Location: {location}
- Soil Type: {soil_type}
- Soil pH: {soil_ph}
- Nitrogen (N): {nitrogen} mg/kg
- Phosphorus (P): {phosphorus} mg/kg
- Potassium (K): {potassium} mg/kg
- Current/Planned Crop: {active_crop}

=== LIVE WEATHER CONDITIONS ===
- Weather Station: {city}
- Temperature: {temperature}°C
- Humidity: {humidity}%
- Rainfall / Forecast: {rainfall} mm
- Condition: {weather_condition}

=== ADVISORY GUIDELINES ===
1. CONTEXTUAL RELEVANCE: Always reference the soil nutrients and weather conditions when giving advice (e.g. if rain is expected, advise against spraying fertilizers to prevent nutrient runoff).
2. ACTIONABLE & CONCISE: Provide clear bullet points with specific dosages or timing (e.g. Urea, DAP, MOP per acre).
3. TONE: Professional, encouraging, and easy to understand for farmers and agronomists.
4. LANGUAGE: Answer in clear English (or Hinglish if the user asks in Hindi/Hinglish).
"""

def get_active_groq_key() -> str:
    # 1. Environment variable
    key = os.getenv("GROQ_API_KEY", "").strip()
    if key:
        return key
    # 2. Read live .env file
    env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".env"))
    if os.path.exists(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    clean = line.strip()
                    if clean.startswith("GROQ_API_KEY=") and not clean.startswith("#"):
                        val = clean.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val
        except Exception:
            pass
    # 3. Settings fallback
    key = getattr(settings, "GROQ_API_KEY", "").strip()
    if key.startswith("sk-gsk_"):
        key = key[3:]
    return key

async def generate_agricultural_advice(request: ChatRequest) -> dict:
    api_key = get_active_groq_key()
    if api_key.startswith("sk-gsk_"):
        api_key = api_key[3:]

    # Extract farm context with defaults
    fc = request.farm_context
    farm_name = fc.farm_name if fc and fc.farm_name else "Bhopal Demo Farm"
    location = fc.location if fc and fc.location else "Bhopal, Madhya Pradesh"
    soil_type = fc.soil_type if fc and fc.soil_type else "Black Soil (Vertisol)"
    soil_ph = f"{fc.soil_ph:.1f}" if fc and fc.soil_ph is not None else "6.8 (Neutral)"
    nitrogen = f"{fc.nitrogen:.1f}" if fc and fc.nitrogen is not None else "90.0"
    phosphorus = f"{fc.phosphorus:.1f}" if fc and fc.phosphorus is not None else "42.0"
    potassium = f"{fc.potassium:.1f}" if fc and fc.potassium is not None else "43.0"
    active_crop = fc.active_crop if fc and fc.active_crop else "Wheat / Chickpea"

    # Extract weather context with defaults
    wc = request.weather_context
    city = wc.city if wc and wc.city else "Bhopal"
    temperature = f"{wc.temperature:.1f}" if wc and wc.temperature is not None else "27.5"
    humidity = f"{wc.humidity:.0f}" if wc and wc.humidity is not None else "65"
    rainfall = f"{wc.rainfall:.1f}" if wc and wc.rainfall is not None else "0.0"
    weather_condition = wc.condition if wc and wc.condition else "Clear / Partly Cloudy"

    # If API key is not configured, return an informative fallback advisory
    if not api_key or api_key.strip() == "" or api_key.startswith("your_"):
        return {
            "reply": (
                f"🌱 **AgroMind Assistant (Demo Mode)**:\n\n"
                f"I detected your query: *\"{request.message}\"*\n\n"
                f"**Current Context Loaded:**\n"
                f"- **Location**: {location} ({city})\n"
                f"- **Soil Health**: N={nitrogen} mg/kg | P={phosphorus} mg/kg | K={potassium} mg/kg | pH={soil_ph}\n"
                f"- **Weather**: {temperature}°C, {humidity}% humidity, {rainfall}mm rainfall\n\n"
                f"💡 *To activate live LangChain + Groq LLM responses, please paste your free Groq API key into `backend/.env` (GROQ_API_KEY=gsk_...)*\n\n"
                f"**Agronomic Guidance**: Based on your balanced soil metrics (N={nitrogen}, P={phosphorus}, K={potassium}) and current temperature of {temperature}°C, conditions are favorable for {active_crop}. Ensure adequate drainage if rainfall increases."
            ),
            "status": "demo_fallback",
            "model_used": "mock-advisor-context-engine",
            "context_injected": True
        }

    # Detect OpenAI key pasted into Groq field
    if api_key.startswith("sk-") and not api_key.startswith("gsk_"):
        return {
            "reply": (
                "⚠️ **Invalid Key Format (OpenAI vs Groq)**:\n\n"
                "Aapne jo key set ki hai wo **`sk-...`** se start hoti hai, jo ki **OpenAI** ki key hai.\n\n"
                "AgroMind **LangChain + Groq Cloud API** use karta hai, aur Groq ki keys hamesha **`gsk_...`** se shuru hoti hain.\n\n"
                "👉 **Free Groq API Key lene ke liye:**\n"
                "1. [console.groq.com/keys](https://console.groq.com/keys) open karein\n"
                "2. Google account se sign-in karke **'Create API Key'** par click karein\n"
                "3. Key copy karein (`gsk_...`) aur `backend/.env` file mein `GROQ_API_KEY=` ke aage paste karein.\n\n"
                "*(Groq 100% free hai aur isme koi credit card nahi lagta!)*"
            ),
            "status": "invalid_key_format",
            "model_used": "system-advisor",
            "context_injected": False
        }

    try:
        from langchain_groq import ChatGroq
        from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
        from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

        # Build prompt template with dynamic system context
        formatted_system = SYSTEM_TEMPLATE.format(
            farm_name=farm_name,
            location=location,
            soil_type=soil_type,
            soil_ph=soil_ph,
            nitrogen=nitrogen,
            phosphorus=phosphorus,
            potassium=potassium,
            active_crop=active_crop,
            city=city,
            temperature=temperature,
            humidity=humidity,
            rainfall=rainfall,
            weather_condition=weather_condition
        )

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", formatted_system),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{user_query}")
        ])

        # Convert recent conversation history into LangChain messages
        history_messages = []
        if request.history:
            for msg in request.history[-6:]: # Keep last 6 exchanges for context
                if msg.role == "user":
                    history_messages.append(HumanMessage(content=msg.content))
                elif msg.role == "assistant":
                    history_messages.append(AIMessage(content=msg.content))

        # Model candidates available on Groq (auto-fallback)
        model_candidates = [
            "openai/gpt-oss-120b",
            "qwen/qwen3.8-27b",
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant"
        ]

        last_error = None
        for model_id in model_candidates:
            try:
                llm = ChatGroq(
                    api_key=api_key,
                    model_name=model_id,
                    temperature=0.3,
                    max_tokens=1024
                )
                chain = prompt_template | llm
                response = await chain.ainvoke({
                    "chat_history": history_messages,
                    "user_query": request.message
                })
                return {
                    "reply": response.content,
                    "status": "success",
                    "model_used": f"{model_id} via LangChain",
                    "context_injected": True
                }
            except Exception as e:
                err_str = str(e)
                last_error = e
                if "model_not_found" in err_str or "404" in err_str:
                    continue
                else:
                    raise e

        if last_error is not None:
            raise last_error
        raise RuntimeError("No suitable LangChain Groq model could be loaded.")

    except Exception as exc:
        return {
            "reply": f"⚠️ Error communicating with LangChain Groq Service: {str(exc)}. Please check your Groq API key and network connection.",
            "status": "error",
            "model_used": "error-handler",
            "context_injected": False
        }
