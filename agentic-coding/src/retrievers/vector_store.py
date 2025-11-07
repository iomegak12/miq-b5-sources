"""
Vector store and retriever setup for document search.
"""
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


class VectorStoreManager:
    """
    Manages vector store creation and retrieval for documents.
    """
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize the VectorStoreManager.
        
        Args:
            chunk_size (int): Size of text chunks for splitting
            chunk_overlap (int): Overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    
    def load_from_web(self, url: str):
        """
        Load documents from a web URL and create a vector store.
        
        Args:
            url (str): URL to load documents from
            
        Returns:
            tuple: (vectorstore, retriever)
        """
        loader = WebBaseLoader(url)
        docs = loader.load()
        documents = self.text_splitter.split_documents(docs)
        
        vectordatabase = FAISS.from_documents(documents, OpenAIEmbeddings())
        retriever = vectordatabase.as_retriever()
        
        return vectordatabase, retriever
    
    def create_from_documents(self, documents):
        """
        Create a vector store from existing documents.
        
        Args:
            documents: List of documents to vectorize
            
        Returns:
            tuple: (vectorstore, retriever)
        """
        split_documents = self.text_splitter.split_documents(documents)
        vectordatabase = FAISS.from_documents(split_documents, OpenAIEmbeddings())
        retriever = vectordatabase.as_retriever()
        
        return vectordatabase, retriever


def create_langsmith_retriever(url: str = "https://docs.smith.langchain.com"):
    """
    Create a retriever specifically for LangSmith documentation.
    
    Args:
        url (str): URL of the LangSmith documentation
        
    Returns:
        Retriever: Configured retriever for LangSmith docs
    """
    manager = VectorStoreManager(chunk_size=1000, chunk_overlap=200)
    _, retriever = manager.load_from_web(url)
    return retriever
