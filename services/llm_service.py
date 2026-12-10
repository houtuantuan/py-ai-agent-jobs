from google import genai
import asyncio
from google.genai.errors import ServerError
from models.job import JobAnalysis



SYSTEM_INSTRUCTION = """
You are a technical recruitment assistant.

Analyze the provided job description.

Rules:
1. Extract only explicitly mentioned technical skills.
2. Separate required skills from bonus skills.
3. Determine the experience level only if it is stated.
4. Extract minimum years only if explicitly mentioned.
5. Use null for missing experience level or years.
6. Do not invent requirements.
7. Write a concise, neutral summary.
"""


async def analyze_job(description: str) -> JobAnalysis:
    client = genai.Client()

    for attempt in range(3):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=description,
                config={
                    "system_instruction": SYSTEM_INSTRUCTION,
                    "response_mime_type": "application/json",
                    "response_schema": JobAnalysis,
                },
            )

            return JobAnalysis.model_validate_json(response.text)

        except ServerError as error:
            if error.code != 503 or attempt == 2:
                raise

            delay = 2**attempt
            print(f"Gemini unavailable. Retrying in {delay}s")
            await asyncio.sleep(delay)


def calculate_match(required_skills: list[str], my_skills: list[str]):
    """Compare required job skills with the candidate's skills, ignoring case."""
    my_skills_set = {skill.lower() for skill in my_skills}

    matched = []
    missing = []

    for skill in required_skills:
        if skill.lower() in my_skills_set:
            matched.append(skill)
        else:
            missing.append(skill)

    score = round(len(matched) / len(required_skills) * 100) if required_skills else 0

    return {"score": score, "matched_skills": matched, "missing_skills": missing}
