from pydantic import BaseModel, Field


class JobRequirement(BaseModel):

    is_job_requirement: bool = Field(
        description="Whether the message contains a job or project requirement"
    )

    role: str | None = Field(
        default=None,
        description="Required job role"
    )

    experience_years: int | None = Field(
        default=None,
        description="Required years of experience"
    )

    budget: float | None = Field(
        default=None,
        description="Budget amount"
    )

    currency: str | None = Field(
        default=None,
        description="Budget currency"
    )

    work_mode: str | None = Field(
        default=None,
        description="Remote, onsite or hybrid"
    )