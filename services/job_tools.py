from services.llm_service import calculate_match

def search_jobs(skill: str) -> list[dict]:
    jobs = [
        {
            "title": "Python Backend Developer",
            "skills": ["Python", "FastAPI", "Docker"],
        },
        {"title": "React Frontend Developer", "skills": ["React", "TypeScript"]},
        {"title": "Fullstack Developer", "skills": ["Python", "React", "AWS"]},
    ]

    return [job for job in jobs if skill.lower() in [s.lower() for s in job["skills"]]]

