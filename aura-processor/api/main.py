



"""
FastAPI Application for AURA Astrological Processor
"""

from fastapi import FastAPI
from api.v1.endpoints import router as v1_router

def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="AURA Astrological Processor API",
        description="API for astrological calculations with accurate timezone handling",
        version="0.1.0",
    )

    # Include API routers
    app.include_router(v1_router, prefix="/api/v1")

    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


