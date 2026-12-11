import requests

from app.core.config import settings
from app.models.search_preferences import SearchPreferences


class ApifyClient:

    def __init__(self):
        self.api_token = settings.apify_api_token
        self.actor_url = settings.apify_actor_url
        self.memory = settings.apify_memory

        if not self.api_token:
            raise ValueError("Apify API token is missing.")

        if not self.actor_url:
            raise ValueError("Apify Actor URL is missing.")

    def search_posts(self, preferences: SearchPreferences) -> list[dict]:

        headers = {
            "Authorization": f"Bearer {self.api_token}"
        }

        params = {
            "memory": self.memory
        }

        payload = {
            "searchQueries": preferences.keywords,
            "postedLimit": preferences.posted_limit,
            "sortBy": preferences.sort_by,
            "maxPosts": preferences.results_per_keyword,
            "includeComments": preferences.include_comments
        }

        response = requests.post(
            url=self.actor_url,
            headers=headers,
            params=params,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        return response.json()