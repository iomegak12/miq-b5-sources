"""
FastAPI application for Agentic RAG REST API.
"""
import logging
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from config import get_llm
from tools.google_search import get_google_search_tool
from tools.wikipedia_tool import get_wikipedia_tool
from tools.arxiv_tool import get_arxiv_tool
from tools.retriever_tool import get_retriever_tool
from retrievers.vector_store import create_langsmith_retriever
from agents.react_agent import create_agent
from api.dependencies import set_agent_instance
from api.routers import agent_router, health_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for application startup and shutdown.
    Initializes the agent and tools at startup.
    """
    logger.info("Starting Agentic RAG API...")
    
    try:
        # Initialize LLM
        logger.info("Initializing LLM...")
        llm = get_llm()
        
        # Initialize tools
        logger.info("Initializing tools...")
        google_search = get_google_search_tool()
        wikipedia = get_wikipedia_tool()
        arxiv = get_arxiv_tool()
        
        # Create retriever for LangSmith documentation
        logger.info("Loading LangSmith documentation and creating vector store...")
        langsmith_retriever = create_langsmith_retriever()
        
        # Create retriever tool
        retriever_tool = get_retriever_tool(
            langsmith_retriever,
            name="langsmith_search",
            description="Search for information about LangSmith. For any questions related to LangSmith, you must use this tool."
        )
        
        # Combine all tools
        tools = [arxiv, google_search, wikipedia, retriever_tool]
        logger.info(f"Loaded {len(tools)} tools: {[tool.name for tool in tools]}")
        
        # Create agent
        logger.info("Creating agent...")
        agent = create_agent(llm, tools)
        
        # Set global agent instance
        set_agent_instance(agent)
        
        logger.info("Agentic RAG API started successfully!")
        
        yield
        
        # Cleanup on shutdown
        logger.info("Shutting down Agentic RAG API...")
        
    except Exception as e:
        logger.error(f"Failed to initialize application: {e}", exc_info=True)
        raise


# Create FastAPI application
app = FastAPI(
    title="Agentic RAG API",
    description="REST API for Agentic Retrieval-Augmented Generation system with multiple tools",
    version="1.0.0",
    docs_url="/api-docs",
    openapi_url="/api-docs.json",
    redoc_url=None,
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure as needed for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router)
app.include_router(agent_router)

# Mount static files (public folder)
# Get the path to the public directory (one level up from src)
public_dir = Path(__file__).parent.parent / "public"
if public_dir.exists():
    app.mount("/", StaticFiles(directory=str(public_dir), html=True), name="static")
    logger.info(f"Serving static files from: {public_dir}")
else:
    logger.warning(f"Public directory not found: {public_dir}")
    
    @app.get("/", include_in_schema=False)
    async def root():
        """Root endpoint - redirects to API docs."""
        return JSONResponse(
            content={
                "message": "Agentic RAG API",
                "version": "1.0.0",
                "docs": "/api-docs",
                "health": "/health"
            }
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
