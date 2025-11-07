"""
Pydantic models for API request/response schemas.
"""
from typing import Optional, List
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Request model for querying the agent."""
    
    question: str = Field(
        ...,
        description="The question to ask the agent",
        min_length=1,
        max_length=2000,
        examples=["Tell me about LangSmith"]
    )
    system_message: Optional[str] = Field(
        None,
        description="Optional system message for additional context",
        max_length=1000
    )


class QueryResponse(BaseModel):
    """Response model for agent queries."""
    
    question: str = Field(..., description="The original question asked")
    answer: str = Field(..., description="The agent's response")
    success: bool = Field(..., description="Whether the query was successful")
    error: Optional[str] = Field(None, description="Error message if the query failed")


class ToolInfo(BaseModel):
    """Information about an available tool."""
    
    name: str = Field(..., description="Name of the tool")
    description: str = Field(..., description="Description of what the tool does")


class HealthResponse(BaseModel):
    """Health check response."""
    
    status: str = Field(..., description="Health status", examples=["healthy"])
    version: str = Field(..., description="API version")
    tools_loaded: int = Field(..., description="Number of tools loaded")
