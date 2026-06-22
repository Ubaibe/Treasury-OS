import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = "openrouter/free"


def analyze_portfolio(portfolio):

    prompt = f"""
Portfolio:

{portfolio}

Analyze:
- Asset allocation
- Risk score
- Strengths
- Weaknesses
- Recommendations
- Expected APY

Respond in markdown.
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are TreasuryOS, an AI financial copilot."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]