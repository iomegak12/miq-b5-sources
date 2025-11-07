# Agentic RAG - Retrieval-Augmented Generation System

A modular, production-ready **Agentic Retrieval-Augmented Generation (RAG)** system with a FastAPI REST API backend and professional web interface. This system combines multiple tools (Google Search, Wikipedia, ArXiv, and custom document retrieval) with a ReAct agent to provide intelligent, context-aware responses.

## 🚀 Features

- **Professional Web Interface**: Responsive, mobile-friendly UI with business-professional design
- **Modular Architecture**: Clean separation of concerns with dedicated modules for tools, agents, retrievers, and API
- **Multiple Knowledge Sources**: 
  - Google Search (real-time web search)
  - Wikipedia (encyclopedia knowledge)
  - ArXiv (research papers)
  - Custom Vector Store (LangSmith documentation)
- **FastAPI REST API**: Production-ready API with automatic OpenAPI documentation
- **Docker Support**: Containerized deployment with Docker and Docker Compose
- **ReAct Agent**: Advanced reasoning and action agent from LangGraph
- **Vector Search**: FAISS-based vector store for efficient document retrieval
- **CORS Enabled**: Full CORS support for web applications

## 📁 Project Structure

```
agentic-coding/
├── public/                          # Web application frontend
│   ├── index.html                   # Home page
│   ├── chat.html                    # Chat interface
│   ├── about.html                   # About page
│   ├── contact.html                 # Contact page
│   ├── css/
│   │   └── styles.css               # Professional business styling
│   └── js/
│       ├── main.js                  # Navigation and common utilities
│       ├── chat.js                  # Chat functionality
│       └── contact.js               # Contact form handling
│
├── src/
│   ├── __init__.py
│   ├── config.py                    # Configuration and environment management
│   ├── main.py                      # Standalone CLI script
│   ├── app.py                       # FastAPI application
│   │
│   ├── api/                         # REST API layer
│   │   ├── __init__.py
│   │   ├── dependencies.py          # Dependency injection
│   │   ├── models/                  # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   └── schemas.py
│   │   └── routers/                 # API route handlers
│   │       ├── __init__.py
│   │       ├── health.py            # Health check endpoint
│   │       └── agent.py             # Agent query endpoints
│   │
│   ├── tools/                       # Tool implementations
│   │   ├── __init__.py
│   │   ├── google_search.py         # Google Search tool
│   │   ├── wikipedia_tool.py        # Wikipedia search tool
│   │   ├── arxiv_tool.py            # ArXiv search tool
│   │   └── retriever_tool.py        # Vector store retriever tool
│   │
│   ├── retrievers/                  # Vector store and retrieval
│   │   ├── __init__.py
│   │   └── vector_store.py          # FAISS vector store manager
│   │
│   ├── agents/                      # Agent implementations
│   │   ├── __init__.py
│   │   └── react_agent.py           # ReAct agent wrapper
│   │
│   └── utils/                       # Utility functions
│       └── __init__.py
│
├── notebooks/                       # Jupyter notebooks (original implementation)
│   └── agentic-rag.ipynb
│
├── requirements.txt                 # Notebook dependencies
├── requirements-api.txt             # API production dependencies
├── Dockerfile                       # Docker image definition
├── docker-compose.yml               # Docker Compose orchestration
├── .dockerignore                    # Docker ignore patterns
├── .gitignore                       # Git ignore patterns
├── .env.example                     # Example environment variables
├── LICENSE                          # MIT License
└── README.md                        # This file
```

## 🛠️ Prerequisites

- Python 3.12+
- Docker and Docker Compose (for containerized deployment)
- OpenAI API key
- Serper API key (for Google Search)

## 📦 Installation

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agentic-coding
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements-api.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   SERPER_API_KEY=your_serper_api_key_here
   MODEL_NAME=gpt-4o
   ```

5. **Run the API server**
   ```bash
   cd src
   python app.py
   ```
   
   Or with uvicorn:
   ```bash
   cd src
   uvicorn app:app --host 0.0.0.0 --port 8000 --reload
   ```

### Docker Deployment

1. **Create `.env` file** (as described above)

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - **Web Interface**: http://localhost:8000
   - **API Documentation**: http://localhost:8000/api-docs
   - **Health Check**: http://localhost:8000/health

4. **Run in detached mode**
   ```bash
   docker-compose up -d
   ```

5. **View logs**
   ```bash
   docker-compose logs -f
   ```

6. **Stop the service**
   ```bash
   docker-compose down
   ```

## 🌐 Web Application

The system includes a professional web interface with the following pages:

### Home Page (`/`)
- Overview of the Agentic RAG system
- Feature highlights
- Available tools showcase
- Call-to-action sections

### Chat Page (`/chat.html`)
- Interactive chat interface
- Real-time communication with the AI agent
- Message history display
- Responsive textarea input
- Loading indicators

### About Page (`/about.html`)
- Detailed system information
- Technology stack
- Use cases and benefits
- Architecture overview

### Contact Page (`/contact.html`)
- Contact form (demo)
- Contact information
- FAQ section
- Business hours

### Design Features
- **Professional Color Scheme**: Blue and orange business colors
- **Responsive Design**: Mobile-first approach, works on all devices
- **Clean Navigation**: Sticky header with mobile hamburger menu
- **Accessibility**: Semantic HTML, proper ARIA labels
- **Performance**: Optimized CSS, minimal JavaScript


## 🌐 API Endpoints

### Health Check
- **GET** `/health`
  - Returns the health status of the API
  - Response includes API version and number of tools loaded

### Query Agent
- **POST** `/api/v1/query`
  - Send a question to the agentic RAG system
  - Request body:
    ```json
    {
      "question": "Tell me about LangSmith",
      "system_message": "Optional context"
    }
    ```
  - Response:
    ```json
    {
      "question": "Tell me about LangSmith",
      "answer": "LangSmith is...",
      "success": true,
      "error": null
    }
    ```

### List Tools
- **GET** `/api/v1/tools`
  - Returns a list of all available tools
  - Response:
    ```json
    [
      {
        "name": "GoogleSearch",
        "description": "Tool description..."
      }
    ]
    ```

## 📖 API Documentation

Once the server is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/api-docs
- **OpenAPI JSON**: http://localhost:8000/api-docs.json
- **Root Info**: http://localhost:8000/

## 🧪 Example Usage

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# Query the agent
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is LangSmith?"}'

# List available tools
curl http://localhost:8000/api/v1/tools
```

### Using Python requests

```python
import requests

# Query the agent
response = requests.post(
    "http://localhost:8000/api/v1/query",
    json={"question": "Tell me about quantum computing"}
)
print(response.json())

# List tools
tools = requests.get("http://localhost:8000/api/v1/tools")
print(tools.json())
```

## 🔧 Configuration

Configuration is managed through environment variables in the `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key (required) | - |
| `SERPER_API_KEY` | Serper API key for Google Search (required) | - |
| `MODEL_NAME` | OpenAI model to use | `gpt-4o` |

## 🏗️ Architecture

### Components

1. **Tools**: Individual search and retrieval tools
   - Google Search: Real-time web search
   - Wikipedia: Encyclopedia knowledge
   - ArXiv: Research paper search
   - Retriever: Custom document vector search

2. **Vector Store**: FAISS-based document storage and retrieval
   - Loads and indexes documents at startup
   - Provides semantic search capabilities

3. **Agent**: ReAct agent from LangGraph
   - Orchestrates tool usage
   - Reasons about which tools to use
   - Generates comprehensive responses

4. **API**: FastAPI REST API
   - Health checks
   - Query endpoints
   - Tool listing
   - Auto-generated documentation

### Request Flow

```
Client Request
    ↓
FastAPI Router
    ↓
Agent (ReAct)
    ↓
Tool Selection & Execution
    ↓
Response Generation
    ↓
Client Response
```

## 🐳 Docker Configuration

### Dockerfile
- Based on `python:3.12-slim` for reliable package compatibility
- Multi-stage build for optimized image size
- Includes health check
- Exposes port 8000

### Docker Compose
- Single service configuration
- Environment variable injection
- Automatic restart policy
- Health checks enabled
- Volume support for logs

## 🧑‍💻 Development

### Running Tests
```bash
# TODO: Add test suite
pytest tests/
```

### Code Style
```bash
# Format code
black src/

# Lint
flake8 src/
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues, questions, or contributions, please open an issue on the repository.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) - Framework for building applications with LLMs
- [LangGraph](https://github.com/langchain-ai/langgraph) - ReAct agent implementation
- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [FAISS](https://github.com/facebookresearch/faiss) - Vector similarity search

---

**Built with ❤️ using LangChain, FastAPI, and Python**
