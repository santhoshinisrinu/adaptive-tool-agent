from app.agent.selector import ToolSelector
from app.tools.registry import ToolRegistry

from app.tools.calculator import calculator
from app.tools.text_analyzer import analyze_text
from app.tools.greeting import greeting
from app.tools.uppercase import uppercase_text
from app.tools.email_validator import validate_email


# Create tool registry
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
    "Analyzes text and counts words, characters and sentences"
)

registry.register_tool(
    "greeting",
    greeting,
    "Handles greetings and basic conversations"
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


# Initialize selector
selector = ToolSelector()

# Test one input first to reduce API requests
user_input = "Calculate 20 + 30"

selected_tool = selector.select_tool(
    user_input,
    registry.get_tools()
)

print("User Input:", user_input)
print("Selected Tool:", selected_tool)