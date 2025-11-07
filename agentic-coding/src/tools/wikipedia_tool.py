"""
Wikipedia search tool.
"""
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


def get_wikipedia_tool():
    """
    Create and return a Wikipedia search tool.
    
    Returns:
        WikipediaQueryRun: Wikipedia search tool instance
    """
    api_wrapper = WikipediaAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=1000
    )
    
    wiki = WikipediaQueryRun(
        name="WikipediaSearch",
        description="Use this tool when you want to analyze for information on Wikipedia by Terms, Keywords or any Topics.",
        api_wrapper=api_wrapper
    )
    
    return wiki
