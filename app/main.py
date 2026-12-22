from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.agent.agent import AdaptiveAgent
from app.tools.registry import ToolRegistry

# Import tools
from app.tools.calculator import calculator
from app.tools.text_analyzer import analyze_text
from app.tools.greeting import greeting
from app.tools.uppercase import uppercase_text
from app.tools.email_validator import validate_email


# Initialize FastAPI
app = FastAPI(
    title="Adaptive Tool Agent",
    description="An AI-powered adaptive tool execution agent",
    version="1.0.0"
)


# Frontend static files
BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"
INDEX_FILE = STATIC_DIR / "index.html"

# Mount static files
app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR, check_dir=False),
    name="static"
)


# Create Tool Registry
registry = ToolRegistry()


# Register tools
registry.register_tool(
    "calculator",
    calculator,
    "Performs mathematical calculations"
)

registry.register_tool(
    "text_analyzer",
    analyze_text,
    "Analyzes text and provides word, character and sentence counts"
)

registry.register_tool(
    "greeting",
    greeting,
    "Responds to greetings"
)

registry.register_tool(
    "uppercase",
    uppercase_text,
    "Converts text into uppercase"
)

registry.register_tool(
    "email_validator",
    validate_email,
    "Validates email addresses"
)


# Initialize Adaptive Agent
agent = AdaptiveAgent(registry)


# Request model
class ChatRequest(BaseModel):
    message: str


# Root endpoint - Frontend
@app.get("/")
def home():

    if INDEX_FILE.exists():
        return FileResponse(INDEX_FILE)

    return {
        "message": "Welcome to Adaptive Tool Agent!",
        "status": "Running successfully",
        "frontend": "index.html not found"
    }


# Health endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    result = agent.run(request.message)

    return result


# Get available tools
@app.get("/tools")
def get_tools():

    tools = registry.get_tools()

    return {
        "available_tools": [
            {
                "name": name,
                "description": details["description"]
            }
            for name, details in tools.items()
        ]
    }


# Get conversation history
@app.get("/history")
def get_history():

    return {
        "history": agent.memory.get_history()
    }


# Clear conversation history
@app.delete("/history")
def clear_history():

    agent.clear_memory()

    return {
        "message": "Conversation history cleared successfully"
    }