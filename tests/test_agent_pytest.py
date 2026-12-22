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

    registry.register_tool(
        "calculator",
        calculator,
        "Performs calculations"
    )

    registry.register_tool(
        "text_analyzer",
        analyze_text,
        "Analyzes text"
    )

    registry.register_tool(
        "greeting",
        greeting,
        "Handles greetings"
    )

    registry.register_tool(
        "uppercase",
        uppercase_text,
        "Converts text to uppercase"
    )

    registry.register_tool(
        "email_validator",
        validate_email,
        "Validates emails"
    )

    return AdaptiveAgent(registry)


# 1. Test Calculator
def test_calculator(agent):
    result = agent.run("Calculate 20 + 30")
    assert result is not None


# 2. Test Text Analyzer
def test_text_analyzer(agent):
    result = agent.run(
        "Analyze this paragraph: Artificial Intelligence is transforming technology."
    )
    assert result is not None


# 3. Test Greeting
def test_greeting(agent):
    result = agent.run("Hello, how are you?")
    assert result is not None


# 4. Test Uppercase
def test_uppercase(agent):
    result = agent.run("Convert hello world into uppercase")
    assert result is not None


# 5. Test Email Validator
def test_email_validator(agent):
    result = agent.run("Validate this email: student@gmail.com")
    assert result is not None


# 6. Test Conversation Memory
def test_conversation_memory(agent):
    agent.run("Calculate 20 + 30")
    result = agent.run("Now multiply that by 2")
    assert result is not None


# 7. Test Tool Chaining
def test_tool_chaining(agent):
    agent.run("Convert hello world into uppercase")
    result = agent.run("Now analyze that text")
    assert result is not None


# 8. Test Empty Input
def test_empty_input(agent):
    result = agent.run("")
    assert result["status"] == "error"


# 9. Test Whitespace Input
def test_whitespace_input(agent):
    result = agent.run("   ")
    assert result["status"] == "error"


# 10. Test Non-String Input
def test_non_string_input(agent):
    result = agent.run(123)

    assert result["status"] == "error"
    assert result["message"] == "Input must be a text string"


# 11. Test Tool Execution Error
def test_tool_execution_error(agent, monkeypatch):

    def fail_execution(tool_name, user_input):
        raise RuntimeError("Simulated tool failure")

    monkeypatch.setattr(
        agent.selector,
        "select_tool",
        lambda *args, **kwargs: "calculator"
    )

    monkeypatch.setattr(
        agent.registry,
        "execute_tool",
        fail_execution
    )

    result = agent.run("Calculate 20 + 30")

    assert result["status"] == "error"
    assert result["message"] == (
        "An unexpected error occurred while processing your request"
    )
