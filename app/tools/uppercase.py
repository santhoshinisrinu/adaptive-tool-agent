def uppercase_text(user_input: str):

    text = user_input.lower()

    if "uppercase" in text:
        text = text.replace("convert", "")
        text = text.replace("into uppercase", "")
        text = text.replace("to uppercase", "")
        text = text.replace("uppercase", "")

    return text.strip().upper()