import asyncio

from google import genai
from google.genai import types
from google.genai.chats import AsyncChat

from models.job import JobAnalysis
from services.llm_service import analyze_job, calculate_match


async def answer_question(
    chat: AsyncChat, question: str, analysis: JobAnalysis, my_skills: list[str]
) -> str:
    def compare_profile() -> dict:
        """Compare the candidate's skills with the job's required skills."""
        # Use the validated requirements and the supplied profile.
        result = calculate_match(analysis.skills, my_skills)
        print("compare_profile:", result)
        return result

    # Let Gemini decide whether this question needs a tool.
    response = await chat.send_message(
        question, config=types.GenerateContentConfig(tools=[compare_profile])
    )
    return response.text or ""


async def main():
    analysis = await analyze_job(
        "We need Python, FastAPI, and Docker. AWS is a bonus."
    )
    my_skills = ["python", "FastAPI"]
    questions = [
        "Which required skills am I missing?",
        "What does API stand for?",
    ]

    async with genai.Client().aio as client:
        for question in questions:
            print("\nQuestion:", question)
            chat = client.chats.create(model="gemini-3.1-flash-lite")
            print("Answer:", await answer_question(chat, question, analysis, my_skills))


if __name__ == "__main__":
    asyncio.run(main())
