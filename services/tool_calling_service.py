from google import genai
from google.genai import types

from services.job_tools import search_jobs


async def ask_job_agent(message: str) -> str:
    client = genai.Client()

    chat = client.aio.chats.create(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(
            tools=[search_jobs],
            temperature=0.2,
        ),
    )

    response = await chat.send_message(message)

    return response.text or ""
