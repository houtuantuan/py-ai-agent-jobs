from services.llm_service import calculate_match
from models.job import ApplicationStatus


def search_jobs(skill: str, location: str | None = None) -> list[dict]:
    jobs = [
        {
            "title": "Python Backend Developer",
            "skills": ["Python", "FastAPI", "Docker"],
            "location": ["Berlin"],
        },
        {
            "title": "React Frontend Developer",
            "skills": ["React", "TypeScript"],
            "location": ["Berlin", "Dresden"],
        },
        {
            "title": "Fullstack Developer",
            "skills": ["Python", "React", "AWS"],
            "location": ["remote"],
        },
    ]

    return [
        job
        for job in jobs
        if skill.lower() in [s.lower() for s in job["skills"]]
        and location.lower() in [l.lower() for l in job["location"]]
    ]


application = ApplicationStatus(title="Fullstack Developer", status="not_applied")
print(application.status)
