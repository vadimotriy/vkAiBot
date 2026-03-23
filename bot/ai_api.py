import requests
import json
import os

from dotenv import load_dotenv

load_dotenv(".env")
api = os.getenv("API")


def get_text_request(question: str) -> str:
    response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {api}",
        "Content-Type": "application/json",
    },
    data=json.dumps({
        "model": "nvidia/nemotron-nano-12b-v2-vl:free",
        "messages": [
            {
            "role": "user",
            "content": question
            }
        ],
        "reasoning": {"enabled": True}
    })
    )

    response = response.json()
    response = response['choices'][0]['message']['content']

    return response