from app.core.config import PROJECT_ROOT
from app.models.candidate import CandidateProfile
from app.models.search_preferences import SearchPreferences


CONFIG_DIR = PROJECT_ROOT / "config"


def load_candidate_profile() -> CandidateProfile:
    file_path = CONFIG_DIR / "candidate_profile.json"

    return CandidateProfile.model_validate_json(
        file_path.read_text(encoding="utf-8")
    )


def load_search_preferences() -> SearchPreferences:
    file_path = CONFIG_DIR / "search_preferences.json"

    return SearchPreferences.model_validate_json(
        file_path.read_text(encoding="utf-8")
    )