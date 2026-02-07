"""Web server entry point for customer service chat UI."""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "web.app:app",
        host="0.0.0.0",
        port=8001,
        reload=True
    )
