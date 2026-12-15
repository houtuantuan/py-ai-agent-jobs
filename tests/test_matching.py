import pytest

from models.job import SkillRequirement
from services.llm_service import calculate_match


def test_partial_match():
    result = calculate_match(
        required_skills=["Python", "Docker", "AWS"],
        my_skills=["Python", "AWS"],
    )
    assert result == {
        "score": 67,
        "matched_skills": ["Python", "AWS"],
        "missing_skills": ["Docker"],
    }


@pytest.mark.parametrize(
    "my_skills, expected_score, expected_matched, expected_missing",
    [
        (["Python", "fastapi"], 100, ["Python", "Backend Framework"], []),
        (["Python"], 50, ["Python"], ["Backend Framework"]),
        (["Python", "FastAPI", "Flask"], 100, ["Python", "Backend Framework"], []),
    ],
    ids=["one-option-ignoring-case", "no-options", "both-options-count-once"],
)
def test_matches_backend_framework_group(
    my_skills, expected_score, expected_matched, expected_missing
):
    backend_group = SkillRequirement(
        label="Backend Framework",
        any_of=["FastAPI", "Flask"],
    )

    result = calculate_match(
        required_skills=["Python", "FastAPI", "Flask"],
        my_skills=my_skills,
        skill_groups=[backend_group],
    )

    assert result == {
        "score": expected_score,
        "matched_skills": expected_matched,
        "missing_skills": expected_missing,
    }
