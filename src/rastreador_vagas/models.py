from datetime import date
from typing import Literal

from pydantic import BaseModel, Field

Status = Literal[
    "nova",
    "descartada",
    "enviada",
    "teste",
    "entrevista",
    "oferta",
    "recusada",
    "sem_resposta",
]

WorkMode = Literal["remote", "hybrid", "onsite"]


class Salary(BaseModel):
    min_amount: float | None = Field(default=None, ge=0)
    max_amount: float | None = Field(default=None, ge=0)
    currency: Literal["BRL", "USD", "EUR"]
    period: Literal["month", "year", "hour"]


class Language(BaseModel):
    name: str
    level: Literal["basic", "intermediate", "advanced", "fluent"] | None = None


class Skill(BaseModel):
    name: str
    level: Literal["basic", "intermediate", "advanced"]


class Requirement(BaseModel):
    name: str
    required: bool
    priority: Literal["low", "medium", "high"]
    evidence: str | None = None


class JobAnalysis(BaseModel):
    summary: str
    requirements: list[Requirement] = []
    languages: list[Language] = []
    work_mode: WorkMode | None = None


class Job(BaseModel):
    id: int
    source: str
    external_id: str | None = None
    title: str = Field(min_length=1)
    company: str = Field(min_length=1)
    url: str
    published_at: date | None = None
    found_at: date
    description: str | None = None
    salary: Salary | None = None
    analysis: JobAnalysis | None = None
    status: Status = "nova"
    applied_at: date | None = None


class Profile(BaseModel):
    desired_roles: list[str]
    expected_salary: Salary
    work_modes: list[WorkMode]
    languages: list[Language]
    skills: list[Skill]
    github: str | None = None
    linkedin: str | None = None
    portfolio: str | None = None
