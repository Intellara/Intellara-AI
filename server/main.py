from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Dict, Any
import uvicorn
import logging

from config.settings import settings
from schemas.chat import ChatRequest, ChatResponse
from agents.orchestrator.orchestrator import OrchestratorAgent
from agents.intent_analyzer.intent_analyzer import IntentAnalyzerAgent
from services.supabase_service import SupabaseService
from utils.helpers import log_user_interaction, sanitize_input

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Intellara.org Agentic AI Chatbot - A command-driven multi-agent system",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
supabase_service = SupabaseService()
orchestrator_agent = OrchestratorAgent()
intent_analyzer = IntentAnalyzerAgent()

@app.get("/")
async def root():
    return {
        "message": "Welcome to Intellara.org Agentic AI Chatbot",
        "mission": "Democratizing education & technology for all students",
        "version": settings.app_version
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint that processes user input through the agentic system.
    """
    try:
        # Sanitize input
        sanitized_message = sanitize_input(request.message)

        # Analyze intent
        intent = await intent_analyzer.analyze_intent(sanitized_message)

        # Process through orchestrator
        response = await orchestrator_agent.process_request(request, intent)

        logger.info(f"Processed request with intent: {intent.primary_intent}")

        # Log the interaction to Supabase if service is available
        if supabase_service.client:
            try:
                await supabase_service.save_chat_interaction(
                    user_id=request.user_id,
                    session_id=request.session_id or "unknown",
                    message=sanitized_message,
                    response=response,
                    intent=intent.primary_intent
                )
            except Exception as log_error:
                logger.error(f"Error logging interaction to Supabase: {str(log_error)}")

        # Log interaction locally as well
        log_user_interaction(
            user_id=request.user_id,
            session_id=request.session_id,
            message=sanitized_message,
            response=response,
            intent=intent.primary_intent
        )

        return ChatResponse(
            message=response,
            intent=intent.primary_intent,
            confidence=intent.confidence,
            agent_used=intent.selected_agent
        )
    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "intellara-agentic-chatbot"}


@app.post("/auth/login")
async def login(email: str, password: str):
    """Login endpoint using Supabase authentication"""
    if not supabase_service.client:
        raise HTTPException(status_code=500, detail="Authentication service not available")

    try:
        user = await supabase_service.authenticate_user(email, password)
        if user:
            return {"success": True, "user_id": user.get("id"), "email": user.get("email")}
        else:
            raise HTTPException(status_code=401, detail="Invalid credentials")
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(status_code=500, detail="Authentication failed")


@app.get("/user/profile")
async def get_user_profile(user_id: str):
    """Get user profile information"""
    if not supabase_service.client:
        raise HTTPException(status_code=500, detail="User service not available")

    try:
        profile = await supabase_service.get_user_profile(user_id)
        if profile:
            return profile
        else:
            raise HTTPException(status_code=404, detail="User profile not found")
    except Exception as e:
        logger.error(f"Profile retrieval error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to retrieve profile")


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )
