from app.llm.factory import create_llm
from app.models.job import JobPost
from app.models.search_preferences import SearchPreferences
from app.services.job_filtering import JobFilteringService


def main():

    preferences = SearchPreferences(
        keywords=[
            "IT Project Manager UAE",
            "Technology Program Manager UAE",
            "Technology Delivery Manager UAE"
        ]
    )

    llm = create_llm()
    filtering = JobFilteringService(llm)

    test_cases = [
        (
            "We are hiring an IT Project Manager in Dubai. "
            "Minimum 5 years of experience managing software projects.",
            True
        ),
        (
            "We are hiring a Project Manager for commercial "
            "fit-out and interior construction projects.",
            False
        ),
        (
            "Here are 25 interview questions every "
            "IT Project Manager should prepare for.",
            False
        ),
        (
            "An oil and gas company is hiring an IT Program "
            "Manager to lead AWS cloud migration projects. "
            "Minimum 7 years of experience.",
            True
        ),
        (
            "We are hiring a Technology Program Manager "
            "with a minimum of 15 years of experience.",
            False
        ),
        (
            "We are hiring a Core Banking Project Manager "
            "to lead a Temenos implementation in Abu Dhabi.",
            True
        )
    ]

    passed = 0

    for number, (content, expected) in enumerate(
        test_cases, start=1
    ):

        post = JobPost(
            activity_id=str(number),
            post_url=f"https://example.com/{number}",
            text=content
        )

        print(f"\n--- Test {number} ---")
        print(f"Post: {post.text}")
        print("Waiting for AI classification...")

        classification = filtering.classify(
            post, preferences
        )

        keep = filtering.should_keep(
            classification, preferences
        )

        print(classification.model_dump_json(indent=2))
        print(f"Expected: {'KEEP' if expected else 'EXCLUDE'}")
        print(f"Actual: {'KEEP' if keep else 'EXCLUDE'}")

        if keep == expected:
            print("Test result: PASS")
            passed += 1
        else:
            print("Test result: FAIL")

    print(f"\nTests passed: {passed}/{len(test_cases)}")


if __name__ == "__main__":
    main()