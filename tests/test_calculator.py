from app.tools.registry import ToolRegistry
from app.tools.calculator import calculator
from app.tools.text_analyzer import analyze_text

registry = ToolRegistry()

# Register Calculator
registry.register_tool(
    name="calculator",
    function=calculator,
    description="Performs mathematical calculations"
)

# Register Text Analyzer
registry.register_tool(
    name="text_analyzer",
    function=analyze_text,
    description="Analyzes text"
)

print("Available tools:", list(registry.get_tools().keys()))

# Calculator test
result1 = registry.execute_tool(
    "calculator",
    "Calculate 10 * 5"
)
print("Calculator Result:", result1)

# Text Analyzer test
result2 = registry.execute_tool(
    "text_analyzer",
    text="Artificial Intelligence is transforming technology. Python is useful for AI development."
)

print("Text Analysis Result:", result2)