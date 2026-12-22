import pytest

from app.agent.agent import AdaptiveAgent
from app.tools.registry import ToolRegistry
from app.tools.calculator import calculator
from app.tools.text_analyzer import analyze_text
from app.tools.greeting import greeting
from app.tools.uppercase import uppercase_text
from app.tools.email_validator import validate_email


@pytest.fixture
def agent():
    registry = ToolRegistry()

    registry.register_tool("calculator", calculator, "Performs calculations")
    registry.register_tool("text_analyzer", analyze_text, "Analyzes text")
    registry.register_tool("greeting", greeting, "Handles greetings")
    registry.register_tool("uppercase", uppercase_text, "Converts text to uppercase")
    registry.register_tool("email_validator", validate_email, "Validates emails")

    return AdaptiveAgent(registry)


def test_calculator(agent):
    result = agent.run("Calculate 20 + 30")
    assert result is not None


def test_text_analyzer(agent):
    result = agent.run(
        "Analyze this paragraph: Artificial Intelligence is transforming technology."
    )
    assert result is not None


def test_greeting(agent):
    result = agent.run("Hello, how are you?")
    assert result is not None


def test_uppercase(agent):
    result = agent.run("Convert hello world into uppercase")
    assert result is not None


def test_email_validator(agent):
    result = agent.run("Validate this email: student@gmail.com")
    assert result is not None


def test_conversation_memory(agent):
    agent.run("Calculate 20 + 30")
    result = agent.run("Now multiply that by 2")
    assert result is not None


def test_tool_chaining(agent):
    agent.run("Convert hello world into uppercase")
    result = agent.run("Now analyze that text")
    assert result is not None