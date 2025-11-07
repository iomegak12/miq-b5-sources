"""
Health check router.
"""
from fastapi import APIRouter
from api.models.schemas import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint.
    Returns the health status of the API.
    """
    from api.dependencies import get_agent_instance
    
    agent = get_agent_instance()
    
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        tools_loaded=len(agent.tools) if agent else 0
    )
