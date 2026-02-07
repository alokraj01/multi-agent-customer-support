"""Pydantic models for API request/response."""

from typing import Optional
from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str
    session_id: str


class ResetRequest(BaseModel):
    """Request model for reset endpoint."""
    session_id: str


class ResetResponse(BaseModel):
    """Response model for reset endpoint."""
    success: bool
    message: str


class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str
    active_sessions: int
