from pythonLearningFiles.day1_match import match_skills


def test_matches_skills_ignoring_case():
    actual_matched_skills = ["Python", "React"]
    actual_missing_skills = ["Docker"]
    required_skills = ["Python", "React", "Docker"]
    my_skills = ["python", "react"]
    result = match_skills(required_skills, my_skills)
    assert actual_matched_skills == result["matched"]
    assert actual_missing_skills == result["missing"]
