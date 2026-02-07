"""FastAPI application for customer service chat UI."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from web.models import (
    ChatRequest, ChatResponse,
    ResetRequest, ResetResponse,
    HealthResponse
)
from web.session_manager import session_manager

app = FastAPI(title="Customer Service Agent", version="1.0.0")

# Thread pool for running sync agent calls
executor = ThreadPoolExecutor(max_workers=10)

# Static files directory
STATIC_DIR = Path(__file__).parent / "static"

# Mount static files
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
async def serve_index():
    """Serve the main chat UI."""
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process a chat message through the agent."""
    session_id, agent = session_manager.get_or_create_session(request.session_id)

    # Run the synchronous agent call in a thread pool
    loop = asyncio.get_event_loop()
    try:
        response = await loop.run_in_executor(
            executor,
            agent.process_message,
            request.message
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return ChatResponse(response=response, session_id=session_id)


@app.post("/api/reset", response_model=ResetResponse)
async def reset(request: ResetRequest):
    """Reset the conversation for a session."""
    success = session_manager.reset_session(request.session_id)

    if success:
        return ResetResponse(success=True, message="Conversation reset successfully")
    else:
        return ResetResponse(success=False, message="Session not found")


@app.get("/api/health", response_model=HealthResponse)
async def health():
    """Health check endpoint."""
    # Clean up expired sessions on health check
    session_manager.cleanup_expired()

    return HealthResponse(
        status="healthy",
        active_sessions=session_manager.session_count()
    )
