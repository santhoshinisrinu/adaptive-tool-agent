from fastapi import FastAPI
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


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Adaptive Tool Agent!",
        "status": "Running successfully"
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