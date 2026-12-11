from pydantic import BaseModel, Field


class SearchPreferences(BaseModel):

    # Search configuration
    keywords: list[str] = Field(min_length=1)
    excluded_keywords: list[str] = Field(default_factory=list)
    results_per_keyword: int = Field(default=8, ge=1)
    posted_limit: str = "week"
    sort_by: str = "date"
    include_comments: bool = False

    # AI filtering configuration
    require_hiring_intent: bool = True
    require_technology_role: bool = True
    require_relevant_role: bool = True
    exclude_minimum_experience_at: int | None = Field(
        default=12, ge=0
    )