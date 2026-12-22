from app.agent.memory import ConversationMemory

# Create memory object
memory = ConversationMemory(max_history=3)

# Add conversations
memory.add_message("Hello", "Hi!")

memory.add_message(
    "What is Python?",
    "Python is a programming language."
)

memory.add_message(
    "What is AI?",
    "AI means Artificial Intelligence."
)

# Display conversation history
print("\n========== CONVERSATION HISTORY ==========")

memory.display_history()

# Test maximum history
print("\n========== TESTING MAX HISTORY ==========")

memory.add_message(
    "What is ML?",
    "ML means Machine Learning."
)

memory.display_history()

# Test clearing memory
print("\n========== CLEARING MEMORY ==========")

memory.clear_memory()

print("Final History:", memory.get_history())
print("\n========== TESTING CONTEXT MEMORY ==========")

memory.add_message("Calculate 20 + 30", 50)

memory.add_message("Calculate 100 + 50", 150)

print("Last Conversation:")
print(memory.get_last_conversation())

print("\nLast User Input:")
print(memory.get_last_user_input())

print("\nLast Agent Response:")
print(memory.get_last_response())