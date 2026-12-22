class ToolRegistry:

    def __init__(self):
        self.tools = {}

    # Register a new tool
    def register_tool(self, name, function, description):

        self.tools[name] = {
            "function": function,
            "description": description
        }

    # Get all registered tools
    def get_tools(self):

        return self.tools

    # Execute a selected tool
    def execute_tool(self, name, *args, **kwargs):

        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")

        tool = self.tools[name]

        return tool["function"](*args, **kwargs)