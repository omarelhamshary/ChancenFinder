from pydantic import BaseModel, Field


class SearchPreferences(BaseModel):
    keywords: list[str] = Field(min_length=1)
    excluded_keywords: list[str] = Field(default_factory=list)
    results_per_keyword: int = Field(default=8, ge=1)