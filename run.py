"""Run the LANCELOT API locally."""

import os

import uvicorn


if __name__ == "__main__":
    uvicorn.run(
        "lancelot.server.app:app",
        host=os.getenv("LANCELOT_HOST", "127.0.0.1"),
        port=int(os.getenv("LANCELOT_PORT", "8765")),
        reload=os.getenv("LANCELOT_RELOAD", "0") == "1",
    )
