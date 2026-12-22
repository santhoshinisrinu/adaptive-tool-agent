class ConversationMemory:

    def __init__(self, max_history=10):

        self.history = []
        self.max_history = max_history

    # Store conversation

    def add_message(self, user_input, agent_response):

        self.history.append({
            "user": user_input,
            "assistant": agent_response
        })

        # Maintain limited conversation history

        if len(self.history) > self.max_history:
            self.history.pop(0)

    # Retrieve complete conversation history

    def get_history(self):

        return self.history.copy()

    # Retrieve latest conversation

    def get_last_conversation(self):

        if not self.history:
            return None

        return self.history[-1].copy()

    # Retrieve previous assistant response

    def get_last_response(self):

        if not self.history:
            return None

        return self.history[-1]["assistant"]

    # Retrieve previous user input

    def get_last_user_input(self):

        if not self.history:
            return None

        return self.history[-1]["user"]

    # Clear conversation history

    def clear_memory(self):

        self.history = []

    # Display conversation history

    def display_history(self):

        for conversation in self.history:

            print("User:", conversation["user"])

            print("Agent:", conversation["assistant"])

            print("-" * 40)