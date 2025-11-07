"""
ReAct Agent setup and execution.
"""
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage, SystemMessage


class AgenticRAG:
    """
    Agentic RAG system using ReAct agent with multiple tools.
    """
    
    def __init__(self, llm, tools):
        """
        Initialize the Agentic RAG system.
        
        Args:
            llm: Language model instance
            tools: List of tools for the agent to use
        """
        self.llm = llm
        self.tools = tools
        self.agent_executor = create_react_agent(llm, tools=tools)
    
    def query(self, question: str, system_message: str = None):
        """
        Query the agent with a question.
        
        Args:
            question (str): The question to ask
            system_message (str): Optional system message for context
            
        Returns:
            dict: Response from the agent
        """
        messages = []
        
        if system_message:
            messages.append(SystemMessage(content=system_message))
        
        messages.append(HumanMessage(content=question))
        
        response = self.agent_executor.invoke({"messages": messages})
        return response
    
    def get_response_content(self, response):
        """
        Extract the content from the agent's response.
        
        Args:
            response (dict): Response from the agent
            
        Returns:
            str: The content of the response
        """
        if "messages" in response and len(response["messages"]) > 0:
            last_message = response["messages"][-1]
            return last_message.content if hasattr(last_message, 'content') else str(last_message)
        return str(response)


def create_agent(llm, tools):
    """
    Create an AgenticRAG instance.
    
    Args:
        llm: Language model instance
        tools: List of tools for the agent
        
    Returns:
        AgenticRAG: Configured agent instance
    """
    return AgenticRAG(llm, tools)
