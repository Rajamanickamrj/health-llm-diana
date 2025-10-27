from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import os
from pathlib import Path
from dotenv import load_dotenv

from services.model_service import ModelService
from services.health_advisor import HealthAdvisor
from services.diana_advisor import DianaHealthAdvisor

load_dotenv()

app = FastAPI(
    title="Diana - Health & Longevity AI",
    description="Interactive AI health advisor with detailed, prescriptive recommendations",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

model_service = ModelService()
health_advisor = HealthAdvisor(model_service)
diana_advisor = DianaHealthAdvisor(model_service)


class HealthQuery(BaseModel):
    query: str
    user_context: Optional[Dict[str, Any]] = None


class ChatMessage(BaseModel):
    message: str
    user_profile: Optional[Dict[str, Any]] = None
    chat_history: Optional[List[Dict[str, str]]] = None


class DetailedPlanRequest(BaseModel):
    plan_type: str  # 'diet', 'exercise', 'sleep', 'supplement'
    user_profile: Dict[str, Any]


class HealthProfile(BaseModel):
    age: int
    gender: str
    weight: float
    height: float
    activity_level: str
    diet_type: Optional[str] = None
    sleep_hours: Optional[float] = None
    stress_level: Optional[str] = None
    medical_conditions: Optional[list[str]] = None


@app.on_event("startup")
async def startup_event():
    await model_service.load_model()


@app.get("/", response_class=HTMLResponse)
async def chat_ui(request: Request):
    """Serve the Diana chat interface"""
    return templates.TemplateResponse("chat.html", {"request": request})


@app.get("/api")
async def api_root():
    return {
        "message": "Diana - Health & Longevity AI API",
        "version": "2.0.0",
        "status": "running",
        "model_loaded": model_service.is_loaded(),
        "chat_ui": "Visit / for interactive chat",
        "api_docs": "Visit /docs for API documentation"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_status": "loaded" if model_service.is_loaded() else "not_loaded"
    }


@app.post("/api/ask")
async def ask_health_question(query: HealthQuery):
    if not model_service.is_loaded():
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        response = await health_advisor.get_advice(
            query.query,
            query.user_context
        )
        return {
            "success": True,
            "response": response,
            "model": model_service.model_name
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat")
async def chat_with_diana(chat: ChatMessage):
    """
    Interactive chat endpoint with Diana - provides detailed, prescriptive advice
    with exact durations, portions, dosages, and measurements
    """
    if not model_service.is_loaded():
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        response = await diana_advisor.chat(
            message=chat.message,
            user_profile=chat.user_profile,
            chat_history=chat.chat_history
        )
        return {
            "success": True,
            "response": response,
            "model": model_service.model_name,
            "advisor": "Diana"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/detailed-plan")
async def get_detailed_plan(request: DetailedPlanRequest):
    """
    Get detailed health plan (diet, exercise, sleep, supplements) with exact specifications
    """
    if not model_service.is_loaded():
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        response = await diana_advisor.get_detailed_plan(
            plan_type=request.plan_type,
            user_profile=request.user_profile
        )
        return {
            "success": True,
            "plan_type": request.plan_type,
            "plan": response,
            "model": model_service.model_name
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analyze-profile")
async def analyze_health_profile(profile: HealthProfile):
    if not model_service.is_loaded():
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        analysis = await health_advisor.analyze_profile(profile.dict())
        return {
            "success": True,
            "analysis": analysis,
            "recommendations": analysis.get("recommendations", [])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/longevity-prediction")
async def predict_longevity(profile: HealthProfile):
    if not model_service.is_loaded():
        raise HTTPException(status_code=503, detail="Model not loaded")

    try:
        prediction = await health_advisor.predict_longevity(profile.dict())
        return {
            "success": True,
            "prediction": prediction
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
