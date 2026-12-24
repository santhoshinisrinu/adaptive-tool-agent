import re


def calculator(user_input: str):

    text = user_input.lower()

    # Extract numbers
    numbers = re.findall(r'\d+(?:\.\d+)?', text)

    if len(numbers) < 2:
        return "Please provide two numbers."

    a = float(numbers[0])
    b = float(numbers[1])

    # Identify mathematical operation
    if "+" in text or any(word in text for word in ["add", "plus", "sum", "addition"]):
        operation = "add"

    elif "*" in text or "×" in text or any(word in text for word in ["multiply", "multiplication", "times"]):
        operation = "multiply"

    elif "-" in text or any(word in text for word in ["subtract", "minus", "difference"]):
        operation = "subtract"

    elif "/" in text or "÷" in text or any(word in text for word in ["divide", "division"]):
        operation = "divide"

    else:
        return "Operation not recognized."

    # Perform calculation
    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":

        if b == 0:
            return "Error: Division by zero is not allowed"

        return a / b