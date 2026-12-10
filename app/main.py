from app.core.config import settings
from app.core.profile_loader import (
    load_candidate_profile,
    load_search_preferences,
)
from app.llm.factory import create_llm


def main():
    print(f"{settings.app_name} is running!")
    print(f"Environment: {settings.app_env}")
    print(f"LLM Provider: {settings.llm_provider}")
    print(f"LLM Model: {settings.llm_model}")
    print(f"Ollama URL: {settings.ollama_base_url}")

    candidate = load_candidate_profile()
    search = load_search_preferences()

    print("\n--- Candidate Profile ---")
    print(f"Name: {candidate.name}")
    print(f"Years of experience: {candidate.years_of_experience}")
    print(f"Skills: {', '.join(candidate.skills)}")

    print("\n--- Search Preferences ---")
    print(f"Keywords: {', '.join(search.keywords)}")
    print(f"Results per keyword: {search.results_per_keyword}")

    print("\n--- AI Integration Test ---")

    llm = create_llm()

   # prompt = input("Enter your prompt: ") #
    prompt = f"""
    You are a recruitment assistant.

    Evaluate the following job opportunity against
    the candidate's professional profile.

    CANDIDATE PROFILE:
    {candidate.model_dump_json(indent=2)}

    JOB DESCRIPTION:
    We are hiring a Cloud Program Manager.

    Requirements:
    - Minimum 5 years of program management experience.
    - Experience with AWS cloud services.
    - Strong stakeholder management skills.
    - Experience managing cross-functional teams.
    - PMP certification preferred.

    INSTRUCTIONS:
    1. Identify the required years of experience.
    2. Explain how the candidate matches the requirements.
    3. Identify missing or unconfirmed qualifications.
    4. Consider transferable skills across industries.
    5. Do not invent candidate experience.
    6. Do not provide numerical scores or percentages.
    7. Keep your response concise.
    """


    print(f"Prompt: {prompt}")
    print("\nWaiting for AI response...\n")

    response = llm.generate(prompt)

    print("AI Response:")
    print(response)


if __name__ == "__main__":
    main()