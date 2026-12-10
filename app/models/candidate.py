from pydantic import BaseModel, Field


class CandidateProfile(BaseModel):
    name: str
    years_of_experience: float = Field(ge=0)
    industry_experience: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    professional_summary: str = ""
    certifications: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)