import re

from app.agent.selector import ToolSelector
from app.agent.memory import ConversationMemory
from app.tools.registry import ToolRegistry


class AdaptiveAgent:

    def __init__(self, registry: ToolRegistry):

        self.registry = registry
        self.selector = ToolSelector()
        self.memory = ConversationMemory()

    # -----------------------------------------
    # 1. CONTEXTUAL CALCULATION
    # -----------------------------------------

    def resolve_context(self, user_input):

        text = user_input.lower().strip()

        last_response = self.memory.get_last_response()

        if not isinstance(last_response, dict):
            return user_input

        if last_response.get("status") != "success":
            return user_input

        previous_result = last_response.get("result")

        if not isinstance(previous_result, (int, float)):
            return user_input

        # Multiply
        match = re.search(
            r"multiply (?:that|it|previous result) by (\d+(?:\.\d+)?)",
            text
        )

        if match:
            return f"Calculate {previous_result} * {match.group(1)}"

        # Divide
        match = re.search(
            r"divide (?:that|it|previous result) by (\d+(?:\.\d+)?)",
            text
        )

        if match:
            return f"Calculate {previous_result} / {match.group(1)}"

        # Add
        match = re.search(
            r"add (\d+(?:\.\d+)?) to (?:that|it|previous result)",
            text
        )

        if match:
            return f"Calculate {previous_result} + {match.group(1)}"

        # Subtract
        match = re.search(
            r"subtract (\d+(?:\.\d+)?) from (?:that|it|previous result)",
            text
        )

        if match:
            return f"Calculate {previous_result} - {match.group(1)}"

        return user_input

    # -----------------------------------------
    # 2. MAIN AGENT EXECUTION
    # -----------------------------------------

    def run(self, user_input: str):

        # Step 1: Validate input
        if not isinstance(user_input, str):

            return {
                "status": "error",
                "message": "Input must be a text string"
            }

        if not user_input.strip():

            return {
                "status": "error",
                "message": "Please provide valid input"
            }

        try:

            # Step 2: Retrieve conversation history
            conversation_history = self.memory.get_history()

            # Step 3: Resolve contextual input
            processed_input = self.resolve_context(user_input)

            tool_input = processed_input

            # Step 4: Context-aware tool chaining
            last_response = self.memory.get_last_response()

            if (
                isinstance(last_response, dict)
                and last_response.get("status") == "success"
            ):

                previous_tool = last_response.get("selected_tool")
                previous_result = last_response.get("result")

                text = user_input.lower()

                if (
                    previous_tool == "uppercase"
                    and isinstance(previous_result, str)
                    and any(
                        word in text
                        for word in ["analyze", "analyse"]
                    )
                    and any(
                        word in text
                        for word in ["that", "it", "text"]
                    )
                ):

                    processed_input = "analyze text"
                    tool_input = previous_result

            # Step 5: Select appropriate tool
            selected_tool = self.selector.select_tool(
                processed_input,
                self.registry.get_tools(),
                conversation_history
            )

            # Step 6: Handle unsupported requests
            if selected_tool is None:

                result = {
                    "status": "error",
                    "message": "No suitable tool found"
                }

                self.memory.add_message(user_input, result)

                return result

            # Step 7: Execute selected tool
            tool_result = self.registry.execute_tool(
                selected_tool,
                tool_input
            )

            # Step 8: Prepare successful response
            result = {
                "status": "success",
                "selected_tool": selected_tool,
                "result": tool_result
            }

            # Step 9: Save conversation
            self.memory.add_message(user_input, result)

            return result

        except Exception:

            # Handle unexpected errors
            result = {
                "status": "error",
                "message": "An unexpected error occurred while processing your request"
            }

            try:
                self.memory.add_message(user_input, result)
            except Exception:
                pass

            return result

    # -----------------------------------------
    # 3. DISPLAY CONVERSATION HISTORY
    # -----------------------------------------

    def show_memory(self):

        self.memory.display_history()

    # -----------------------------------------
    # 4. CLEAR CONVERSATION HISTORY
    # -----------------------------------------

    def clear_memory(self):

        self.memory.clear_memory()