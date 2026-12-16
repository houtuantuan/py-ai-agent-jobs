from pydantic import BaseModel, Field
from datetime import datetime


class SkillRequirement(BaseModel):
    label: str
    any_of: list[str]


class JobCreate(BaseModel):
    title: str = Field(min_length=3)
    salary: int | None = Field(default=None, ge=0)


class Job(JobCreate):
    id: int


class ExternalJob(BaseModel):
    provider: str
    title: str
    salary: int | None = None


class JobAnalysisRequest(BaseModel):
    description: str = Field(min_length=20)


class JobAnalysis(BaseModel):
    skills: list[str]
    bonus_skills: list[str]
    experience_level: str | None = None
    minimum_years: int | None = None
    summary: str
    requirement_skill_groups: list[SkillRequirement] = Field(default_factory=list)


class JobMatchResult(BaseModel):
    analysis: JobAnalysis
    score: int
    matched_skills: list[str]
    missing_skills: list[str]


class JobMatchRequest(BaseModel):
    description: str = Field(min_length=20)
    my_skills: list[str]


class ApplicationStatus(BaseModel):
    title: str
    status: str
    applied_at: datetime | None = None
