from pydantic import BaseModel
from typing import Optional, Dict, Any, List


class ChatRequest(BaseModel):
    """
    Schema for chat requests to the agentic system.
    """
    message: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    """
    Schema for chat responses from the agentic system.
    """
    message: str
    intent: str
    confidence: float
    agent_used: str
    context: Optional[Dict[str, Any]] = None
    suggestions: Optional[List[str]] = None


class IntentClassification(BaseModel):
    """
    Schema for intent classification results.
    """
    primary_intent: str
    confidence: float
    selected_agent: str
    secondary_intents: Optional[List[str]] = None
    entities: Optional[Dict[str, Any]] = None