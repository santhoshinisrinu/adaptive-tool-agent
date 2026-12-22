import os
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class ToolSelector:

    def __init__(self):

        # Initialize Groq API

        api_key = os.getenv("GROQ_API_KEY")

        self.client = Groq(api_key=api_key) if api_key else None

        self.llm_available = self.client is not None

        # Groq model configuration

        self.model = os.getenv(
            "GROQ_MODEL",
            "qwen/qwen3.8-27b"
        )

    # -----------------------------------------
    # 1. RULE-BASED FALLBACK TOOL SELECTION
    # -----------------------------------------

    def fallback_select_tool(self, user_input, available_tools):

        text = user_input.lower().strip()

        # 1. Email Validation

        if (
            "email" in text
            or "validate" in text
            or "is valid" in text
            or re.search(r'[\w.+-]+@[\w-]+\.[\w.-]+', text)
        ):

            if "email_validator" in available_tools:
                return "email_validator"

        # 2. Calculator

        if (
            any(word in text for word in [
                "calculate", "plus", "add",
                "subtract", "minus", "multiply",
                "divide", "sum", "difference",
                "product"
            ])
            or re.search(
                r'\d+(?:\.\d+)?\s*[+\-*/]\s*\d+(?:\.\d+)?',
                text
            )
        ):

            if "calculator" in available_tools:
                return "calculator"

        # 3. Uppercase Conversion

        if (
            "uppercase" in text
            or "capital letters" in text
            or "convert to caps" in text
        ):

            if "uppercase" in available_tools:
                return "uppercase"

        # 4. Text Analysis

        if any(word in text for word in [
            "analyze", "analyse",
            "text analysis", "word count",
            "character count"
        ]):

            if "text_analyzer" in available_tools:
                return "text_analyzer"

        # 5. Greeting

        if (
            re.search(r'\b(hello|hi|hey)\b', text)
            or any(phrase in text for phrase in [
                "good morning",
                "good afternoon",
                "good evening",
                "how are you"
            ])
        ):

            if "greeting" in available_tools:
                return "greeting"

        return None

    # -----------------------------------------
    # 2. LLM-BASED TOOL SELECTION
    # -----------------------------------------

    def select_tool(
        self,
        user_input: str,
        available_tools: dict,
        conversation_history=None
    ):

        # Check available tools

        if not available_tools:
            return None

        # Use fallback if LLM is unavailable

        if not self.llm_available:

            return self.fallback_select_tool(
                user_input,
                available_tools
            )

        # Prepare tool descriptions

        tool_descriptions = "\n".join(
            [
                f"{name}: {details.get('description', 'No description available')}"
                for name, details in available_tools.items()
            ]
        )

        # Prepare conversation history

        history_text = ""

        if conversation_history:

            for conversation in conversation_history:

                history_text += (
                    f"User: {conversation.get('user', '')}\n"
                    f"Assistant: {conversation.get('assistant', '')}\n"
                )

        # ---------------------------------
        # Call Groq LLM
        # ---------------------------------

        try:

            response = self.client.chat.completions.create(

                model=self.model,

                messages=[

                    {
                        "role": "system",

                        "content": f"""
You are an intelligent AI tool selection system.

Your task is to select the most suitable tool
for the user's current request.

AVAILABLE TOOLS:

{tool_descriptions}

PREVIOUS CONVERSATION:

{history_text}

RULES:

1. Understand the user's current intention.
2. Use conversation history when relevant.
3. Select only from available tools.
4. Never invent a tool.
5. If no tool is suitable, return none.
6. Return ONLY the exact tool name or none.
7. Do not provide explanations.
"""
                    },

                    {
                        "role": "user",
                        "content": user_input
                    }

                ],

                temperature=0,
                max_completion_tokens=50

            )

            # Extract LLM response

            selected_tool = response.choices[0].message.content

            if not selected_tool:

                return self.fallback_select_tool(
                    user_input,
                    available_tools
                )

            selected_tool = selected_tool.strip().lower()

            selected_tool = selected_tool.strip("\"'`")

            # Validate selected tool

            if selected_tool == "none":

                return None

            if selected_tool in available_tools:

                return selected_tool

            # Fallback for invalid LLM response

            print("Invalid tool returned by LLM.")

            return self.fallback_select_tool(
                user_input,
                available_tools
            )

        # ---------------------------------
        # ERROR HANDLING
        # ---------------------------------

        except Exception as e:

            print("LLM Error:", e)

            # Handle API rate limit

            if getattr(e, "status_code", None) == 429:

                print(
                    "Groq API rate limit reached."
                )

                # Disable LLM for the current execution

                self.llm_available = False

            print(
                "Switching to Rule-Based Tool Selection..."
            )

            return self.fallback_select_tool(
                user_input,
                available_tools
            )