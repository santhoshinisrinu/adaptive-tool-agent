import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")

if not api_key:
    print("Groq API key not found!")
else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": "Hello! Introduce yourself briefly."
                }
            ],
            temperature=0,
            max_completion_tokens=100
        )

        print("Groq API Connected Successfully!")
        print(response.choices[0].message.content)

    except Exception as e:
        print("Groq API Error:", e)