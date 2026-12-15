from fastapi import APIRouter, HTTPException, Query
from models.job import (
    Job,
    JobCreate,
    ExternalJob,
    JobAnalysisRequest,
    JobAnalysis,
    JobMatchRequest,
    JobMatchResult,
)
from services import job_service
from services.external_job_service import fetch_all_jobs, fetch_with_retry
import httpx
from services.llm_service import analyze_job
from services.llm_service import calculate_match
from utils.helpers import get_ungrouped_skills, match_skill_groups

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/external", response_model=list[ExternalJob])
async def get_external_jobs() -> list[ExternalJob]:
    return await fetch_all_jobs()


@router.get("/", response_model=list[Job])
def get_jobs(min_salary: int | None = Query(default=None, ge=0)) -> list[Job]:
    return job_service.get_all_jobs(min_salary)


@router.post("/", response_model=Job, status_code=201)
def create_job(data: JobCreate) -> Job:
    return job_service.create_job(data.title, data.salary)


@router.get("/retry-demo")
async def retry_demo():
    try:
        return await fetch_with_retry("https://jsonplaceholder.typicode.com/posts/1")
    except httpx.HTTPError:
        raise HTTPException(status_code=503, detail="External service unavailable")


@router.get("/{job_id}", response_model=Job)
def get_job(job_id: int) -> Job:
    job = job_service.find_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.post("/analyze", response_model=JobAnalysis)
async def analyze_job_description(data: JobAnalysisRequest) -> JobAnalysis:
    return await analyze_job(data.description)


@router.post("/match", response_model=JobMatchResult)
async def match_jobs(data: JobMatchRequest) -> JobMatchResult:
    analysis = await analyze_job(data.description)
    groups = analysis.requirement_skill_groups

    ungroup_result = get_ungrouped_skills(analysis.skills, groups)
    match_result = calculate_match(ungroup_result, data.my_skills, groups)

    return JobMatchResult(analysis=analysis, **match_result)
