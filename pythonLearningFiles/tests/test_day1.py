from day7_match import match_skills

required_skills = ["TypeScript", "FastAPI", "SQL"]
my_skills = ["sql", "typescript"]


def test_day7_match_skills():
    actuall_matched_skills = ["TypeScript", "SQL"]
    actuall_missing_skills = ["FastAPI"]
    result = match_skills(required_skills, my_skills)
    assert actuall_matched_skills == result["matched"]
    assert actuall_missing_skills == result["missing"]
