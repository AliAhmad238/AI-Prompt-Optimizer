import os
from openai import OpenAI

def optimize_with_llm(prompt: str, api_key: str) -> str:
    client = OpenAI(
        base_url="https://api.aimlapi.com/v1",
        api_key=api_key,
    )

    response = client.chat.completions.create(
        model="openai/gpt-5-chat-latest",
        messages=[
            {
                "role": "system",
                "content": "You are an AI assistant that shortens and optimizes prompts to reduce token usage while maintaining meaning.",
            },
            {
                "role": "user",
                "content": f"Shorten and optimize the following prompt: {prompt}"
            },
        ],
    )

    message = response.choices[0].message.content
    return message
