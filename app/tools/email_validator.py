import re


def validate_email(user_input: str):

    email_pattern = r'[\w.+-]+@[\w-]+\.[\w.-]+'

    match = re.search(email_pattern, user_input)

    if not match:
        return {
            "valid": False,
            "message": "No email address found"
        }

    email = match.group()

    pattern = r'^[\w.+-]+@[\w-]+\.[\w.-]+$'

    if re.match(pattern, email):

        return {
            "email": email,
            "valid": True,
            "message": "Valid email address"
        }

    return {
        "email": email,
        "valid": False,
        "message": "Invalid email address"
    }