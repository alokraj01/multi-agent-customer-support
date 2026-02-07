"""Thread-safe session management for CustomerServiceAgent instances."""

import threading
import time
import uuid
from typing import Optional
from src.agent import CustomerServiceAgent


class SessionManager:
    """Manages agent sessions with thread-safe access and automatic cleanup."""

    SESSION_TIMEOUT = 30 * 60  # 30 minutes in seconds

    def __init__(self):
        self._sessions: dict[str, dict] = {}
        self._lock = threading.Lock()

    def create_session(self) -> str:
        """Create a new session with a fresh agent instance."""
        session_id = str(uuid.uuid4())
        with self._lock:
            self._sessions[session_id] = {
                "agent": CustomerServiceAgent(),
                "last_access": time.time()
            }
        return session_id

    def get_agent(self, session_id: str) -> Optional[CustomerServiceAgent]:
        """Get the agent for a session, updating last access time."""
        with self._lock:
            session = self._sessions.get(session_id)
            if session:
                session["last_access"] = time.time()
                return session["agent"]
            return None

    def get_or_create_session(self, session_id: Optional[str]) -> tuple[str, CustomerServiceAgent]:
        """Get existing session or create new one. Returns (session_id, agent)."""
        if session_id:
            agent = self.get_agent(session_id)
            if agent:
                return session_id, agent

        # Create new session if not found or not provided
        new_session_id = self.create_session()
        agent = self.get_agent(new_session_id)
        return new_session_id, agent

    def reset_session(self, session_id: str) -> bool:
        """Reset the agent for a session. Returns True if session existed."""
        with self._lock:
            session = self._sessions.get(session_id)
            if session:
                session["agent"].reset()
                session["last_access"] = time.time()
                return True
            return False

    def delete_session(self, session_id: str) -> bool:
        """Delete a session. Returns True if session existed."""
        with self._lock:
            if session_id in self._sessions:
                del self._sessions[session_id]
                return True
            return False

    def cleanup_expired(self) -> int:
        """Remove expired sessions. Returns count of removed sessions."""
        current_time = time.time()
        expired = []

        with self._lock:
            for session_id, session in self._sessions.items():
                if current_time - session["last_access"] > self.SESSION_TIMEOUT:
                    expired.append(session_id)

            for session_id in expired:
                del self._sessions[session_id]

        return len(expired)

    def session_count(self) -> int:
        """Return the number of active sessions."""
        with self._lock:
            return len(self._sessions)


# Global session manager instance
session_manager = SessionManager()
