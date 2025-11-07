"""
Configuration module for Agentic RAG application.
Handles environment variables and LLM setup.
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
load_dotenv()


def get_llm():
    """
    Initialize and return the ChatOpenAI LLM instance.
    
    Returns:
        ChatOpenAI: Configured LLM instance
    """
    return ChatOpenAI(
        model=os.environ.get("MODEL_NAME", "gpt-4o"),
        max_tokens=2000,
        temperature=0.1,
        openai_api_key=os.environ["OPENAI_API_KEY"]
    )


def get_openai_api_key():
    """
    Get the OpenAI API key from environment variables.
    
    Returns:
        str: OpenAI API key
    """
    return os.environ.get("OPENAI_API_KEY")


def get_serper_api_key():
    """
    Get the Serper API key from environment variables.
    
    Returns:
        str: Serper API key
    """
    return os.environ.get("SERPER_API_KEY")
