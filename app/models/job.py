from datetime import datetime

from pydantic import BaseModel


class JobPost(BaseModel):

    activity_id: str
    post_url: str
    title: str = ""
    text: str
    author_name: str = ""
    author_url: str = ""
    search_query: str = ""
    published_at: datetime | None = None