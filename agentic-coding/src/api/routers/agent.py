"""
Agent query router.
"""
from fastapi import APIRouter, HTTPException
from typing import List
from api.models.schemas import QueryRequest, QueryResponse, ToolInfo
from api.dependencies import get_agent_instance

router = APIRouter(prefix="/api/v1", tags=["Agent"])


@router.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    """
    Query the agentic RAG system.
    
    Send a question to the agent and receive an answer based on the available tools
    and knowledge sources.
    """
    try:
        agent = get_agent_instance()
        
        if not agent:
            raise HTTPException(
                status_code=503,
                detail="Agent not initialized. Please check server logs."
            )
        
        response = agent.query(request.question, request.system_message)
        answer = agent.get_response_content(response)
        
        return QueryResponse(
            question=request.question,
            answer=answer,
            success=True,
            error=None
        )
    
    except Exception as e:
        return QueryResponse(
            question=request.question,
            answer="",
            success=False,
            error=str(e)
        )


@router.get("/tools", response_model=List[ToolInfo])
async def list_tools():
    """
    List all available tools.
    
    Returns information about all tools that the agent can use to answer queries.
    """
    try:
        agent = get_agent_instance()
        
        if not agent:
            raise HTTPException(
                status_code=503,
                detail="Agent not initialized. Please check server logs."
            )
        
        tools_info = [
            ToolInfo(
                name=tool.name,
                description=tool.description if hasattr(tool, 'description') else "No description available"
            )
            for tool in agent.tools
        ]
        
        return tools_info
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
