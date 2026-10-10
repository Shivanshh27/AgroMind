from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.session import engine
from app.database.base import Base
from app.routes import auth, recommendations, weather, chat
from app.ml.model_loader import ModelLoader

# Create DB tables
Base.metadata.create_all(bind=engine)

# Load ML model singleton into memory
ModelLoader.get_instance()

app = FastAPI(
    title="AgroMind API Gateway",
    description="AI Agricultural Decision Support Gateway",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(recommendations.router, prefix="/api/recommendations", tags=["Recommendations"])
app.include_router(weather.router, prefix="/api/weather", tags=["Weather"])
app.include_router(chat.router, prefix="/api/chat", tags=["AI Assistant"])

@app.get("/")
def root():
    return {"status": "online", "message": "Welcome to AgroMind API"}
