"""
Main execution script for Agentic RAG application.
"""
from config import get_llm
from tools.google_search import get_google_search_tool
from tools.wikipedia_tool import get_wikipedia_tool
from tools.arxiv_tool import get_arxiv_tool
from tools.retriever_tool import get_retriever_tool
from retrievers.vector_store import create_langsmith_retriever
from agents.react_agent import create_agent


def setup_tools():
    """
    Set up all tools for the agent.
    
    Returns:
        list: List of configured tools
    """
    # Initialize basic tools
    google_search = get_google_search_tool()
    wikipedia = get_wikipedia_tool()
    arxiv = get_arxiv_tool()
    
    # Create retriever for LangSmith documentation
    print("Loading LangSmith documentation...")
    langsmith_retriever = create_langsmith_retriever()
    
    # Create retriever tool
    retriever_tool = get_retriever_tool(
        langsmith_retriever,
        name="langsmith_search",
        description="Search for information about LangSmith. For any questions related to LangSmith, you must use this tool."
    )
    
    # Combine all tools
    tools = [arxiv, google_search, wikipedia, retriever_tool]
    
    return tools


def main():
    """
    Main execution function.
    """
    print("Initializing Agentic RAG system...")
    
    # Get LLM
    llm = get_llm()
    
    # Setup tools
    tools = setup_tools()
    
    print(f"Loaded {len(tools)} tools: {[tool.name for tool in tools]}")
    
    # Create agent
    agent = create_agent(llm, tools)
    
    print("\nAgentic RAG system ready!")
    print("-" * 50)
    
    # Example query
    question = "Tell me about LangSmith"
    print(f"\nQuestion: {question}")
    print("\nProcessing...")
    
    response = agent.query(question)
    
    print("\nResponse:")
    print("-" * 50)
    print(agent.get_response_content(response))
    print("-" * 50)
    
    # You can add more queries here or make it interactive
    # Example of another query:
    # question2 = "What are the latest developments in quantum computing?"
    # response2 = agent.query(question2)
    # print(f"\n\nQuestion: {question2}")
    # print(agent.get_response_content(response2))


if __name__ == "__main__":
    main()
