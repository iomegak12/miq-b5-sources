"""
Retriever tool for searching through vectorized documents.
"""
try:
    from langchain.tools.retriever import create_retriever_tool
except ImportError:
    # For newer versions of langchain
    from langchain_core.tools import create_retriever_tool


def get_retriever_tool(retriever, name: str = "langsmith_search", description: str = None):
    """
    Create a retriever tool from a vector database retriever.
    
    Args:
        retriever: The retriever instance from a vector database
        name (str): Name of the tool
        description (str): Description of what the tool does
        
    Returns:
        Tool: Retriever tool instance
    """
    if description is None:
        description = f"Search for information about {name}. For any questions related to {name}, you must use this tool."
    
    retriever_tool = create_retriever_tool(
        retriever,
        name,
        description
    )
    
    return retriever_tool
