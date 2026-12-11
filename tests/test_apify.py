from app.integrations.apify import ApifyClient
from app.models.search_preferences import SearchPreferences


def main():

    preferences = SearchPreferences(
        keywords=["IT project manager UAE"],
        results_per_keyword=50,
        posted_limit="week",
        sort_by="relevance",
        include_comments=False
    )

    apify = ApifyClient()

    print("Searching LinkedIn posts...")
    print("Waiting for Apify response...")

    posts = apify.search_posts(preferences)

    valid_posts = [
        post for post in posts
        if post.get("ok") and post.get("postUrl")
    ]

    print(f"\nTotal posts retrieved: {len(valid_posts)}\n")

    for number, post in enumerate(valid_posts, start=1):
        print(f"{number}. {post['postUrl']}")


if __name__ == "__main__":
    main()