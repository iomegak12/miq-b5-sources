"""
ArXiv research paper search tool.
"""
from langchain_community.utilities import ArxivAPIWrapper
from langchain_community.tools import ArxivQueryRun


def get_arxiv_tool():
    """
    Create and return an ArXiv search tool.
    
    Returns:
        ArxivQueryRun: ArXiv search tool instance
    """
    arxiv_wrapper = ArxivAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=1000
    )
    
    arxiv = ArxivQueryRun(api_wrapper=arxiv_wrapper)
    
    return arxiv
