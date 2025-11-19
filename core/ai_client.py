import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def load_prompt():
    path = Path(__file__).parents[1] / "prompts" / "fix_prompt.txt"
    return path.read_text(encoding="utf-8")

def query_ai(code_content, traceback):
    system_prompt = load_prompt()

    user_message = f"""
=== CODE SOURCE ===
{code_content}

=== STACK TRACE ===
{traceback}
"""

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        temperature=0.1
    )

    return completion.choices[0].message.content
