import os
from groq import Groq
import sys
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("GROQ_API_KEY not found in environment variables.")
    sys.exit(1)

client = Groq(api_key=api_key)

try:
    print("Testing Groq connection...")
    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": "Hello, respond with one word: Success."
            }
        ],
        model="llama-3.3-70b-versatile"
    )
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"Error occurred: {e}")
    sys.exit(1)
