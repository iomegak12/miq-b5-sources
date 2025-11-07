"""
Google Search tool using Serper API.
"""
from langchain_core.tools import tool
from langchain_community.utilities import GoogleSerperAPIWrapper


@tool("GoogleSearch")
def search(query_string: str):
    """
    Useful to search for any kinds of information and
    when you need to search the internet for any kinds of information, use this tool.
    Prefer this tool when you search for long queries.
    Should not be used for Article search or Topic Search.
    You should use this only when you need to get real-time information about a topic.
    
    Args:
        query_string (str): The search query
        
    Returns:
        str: Search results
    """
    search_wrapper = GoogleSerperAPIWrapper()
    return search_wrapper.run(query_string)


def get_google_search_tool():
    """
    Return the Google Search tool instance.
    
    Returns:
        Tool: Google Search tool
    """
    return search
