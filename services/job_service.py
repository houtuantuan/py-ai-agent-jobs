from models.job import Job

jobs = [
    Job(id=1, title="AI Engineer", salary=75000),
    Job(id=2, title="Python Developer", salary=68000),
]

next_id = 3


def get_all_jobs(min_salary: int | None = None) -> list[Job]:
    if min_salary is None:
        return jobs
    return [job for job in jobs if job.salary and job.salary >= min_salary]


def find_job(job_id: int) -> Job | None:
    for job in jobs:
        if job.id == job_id:
            return job
    return None


def create_job(title: str, salary: int | None = None) -> Job:
    global next_id
    job = Job(id=next_id, title=title, salary=salary)
    next_id += 1
    jobs.append(job)
    return job
