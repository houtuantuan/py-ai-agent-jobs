from google import genai
import asyncio
from google.genai.errors import ServerError
from models.job import JobAnalysis, SkillRequirement
from utils.helpers import get_ungrouped_skills, match_skill_groups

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
8. For each requirement that can be satisfied by more than one technology, add one entry to requirement_skill_groups. Put only explicitly named technologies in any_of. Use label for the general requirement. For example, “Framework A, Framework B, or similar” becomes one group with Framework A and Framework B as named options.
"""


async def analyze_job(description: str) -> JobAnalysis:
    client = genai.Client()

    for attempt in range(3):
        try:
            response = await client.aio.models.generate_content(
                model="gemini-3.5-flash-lite",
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


def calculate_match(
    required_skills: list[str],
    my_skills: list[str],
    skill_groups: list[SkillRequirement] | None = None,
):
    """Compare required job skills with the candidate's skills, ignoring case."""
    groups = skill_groups if skill_groups is not None else []
    ungrouped_skills = get_ungrouped_skills(required_skills, groups)

    my_skills_set = {skill.lower() for skill in my_skills}

    matched_skill_groups = match_skill_groups(groups, my_skills)
    matched = []
    missing = []

    for skill in ungrouped_skills:
        if skill.lower() in my_skills_set:
            matched.append(skill)
        else:
            missing.append(skill)

    combined_result = {
        "matched_skills": matched + matched_skill_groups["matched"],
        "missing_skills": missing + matched_skill_groups["missing"],
    }
    matched_count = len(combined_result["matched_skills"])
    missing_count = len(combined_result["missing_skills"])
    total_requirements = matched_count + missing_count

    score = 0
    if total_requirements > 0:
        score = round(matched_count / total_requirements * 100)

    return {"score": score, **combined_result}
