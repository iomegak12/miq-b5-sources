"""
API dependencies and dependency injection.
"""
from typing import Optional
from agents.react_agent import AgenticRAG

# Global agent instance
_agent_instance: Optional[AgenticRAG] = None


def set_agent_instance(agent: AgenticRAG):
    """
    Set the global agent instance.
    
    Args:
        agent: The AgenticRAG instance to set
    """
    global _agent_instance
    _agent_instance = agent


def get_agent_instance() -> Optional[AgenticRAG]:
    """
    Get the global agent instance.
    
    Returns:
        Optional[AgenticRAG]: The agent instance or None if not initialized
    """
    return _agent_instance
