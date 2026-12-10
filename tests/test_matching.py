from services.llm_service import calculate_match

def test_partial_match():
    result= calculate_match(
        required_skills=["Python", "Docker", "AWS"],
        my_skills=["Python", "AWS"]
    )