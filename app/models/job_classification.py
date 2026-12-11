from pydantic import BaseModel, Field


class JobClassification(BaseModel):

    is_hiring: bool
    is_technology_role: bool
    is_relevant_role: bool

    job_title: str = ""
    minimum_years_of_experience: int | None = Field(
        default=None, ge=0
    )

    reason: str