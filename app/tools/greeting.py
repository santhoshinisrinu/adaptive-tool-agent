def greeting(user_input: str):

    text = user_input.lower()

    if "hello" in text or "hi" in text:
        return "Hello! How can I help you today?"

    elif "good morning" in text:
        return "Good morning! Have a great day!"

    elif "good evening" in text:
        return "Good evening! How can I assist you?"

    elif "how are you" in text:
        return "I'm doing great! How can I help you?"

    else:
        return "Hello! Nice to meet you!"