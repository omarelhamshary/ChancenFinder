# ChancenFinder

A configurable AI-powered career and recruitment assistant designed to discover, evaluate and manage job opportunities based on individual candidate profiles and search preferences.

## Project Objectives

- Discover job opportunities using configurable search keywords.
- Extract job requirements and required years of experience.
- Evaluate job opportunities against the candidate's professional background.
- Identify transferable skills across different industries.
- Generate personalised recruiter outreach drafts.
- Maintain a persistent history of discovered opportunities.
- Support interchangeable local and cloud-based AI models.
- Enable different users to configure their own search preferences and candidate profiles.

## Architecture

ChancenFinder follows a modular monolith architecture based on the following design principles:

- Separation of Concerns
- Model Independence
- User Independence
- Search Independence
- Hybrid Architecture
- Human-in-the-Loop (HITL)
- Factual Validation
- Modularity

Python handles data processing, integrations, validation and business logic, while the LLM handles natural language understanding, job evaluation and message generation.

## Project Structure

```text
ChancenFinder/
├── app/
│   ├── agents/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── integrations/
│   ├── llm/
│   ├── models/
│   ├── services/
│   └── main.py
├── config/
│   ├── candidate_profile.example.json
│   ├── candidate_profile.json
│   ├── search_preferences.example.json
│   └── search_preferences.json
├── tests/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Configuration

### Search Preferences

The `config/search_preferences.json` file contains:

- Search keywords
- Preferred locations
- Excluded keywords
- Number of results per keyword

Search preferences can be modified without changing the application code.

### Candidate Profile

The `config/candidate_profile.json` file contains:

- Candidate name
- Years of professional experience
- Industry experience
- Professional skills
- Professional summary
- Certifications
- Languages

Industry experience provides context for job evaluation and is not used as a mandatory search filter.

### AI Model Configuration

The `.env` file controls:

- LLM provider
- LLM model
- Inference server URL
- External API credentials

The application is designed to support interchangeable AI providers without requiring changes to its core business logic.

## Job Evaluation

The AI agent evaluates job opportunities using the candidate's verified professional background, experience and transferable skills.

The evaluation follows these principles:

- No numerical scoring or matching percentages.
- No automatic rejection based on industry differences.
- Recognition of transferable skills.
- Identification of missing qualifications.
- No fabrication of candidate experience.
- Clear identification of unspecified job requirements.

### Expected Output

The job search report contains three columns:

| Number | Link to original post | Agent comment |
| --- | --- | --- |
| 1 | Job post URL | Required years of experience and qualitative evaluation of candidate suitability. |

The candidate makes the final decision on which opportunities to pursue.

## Human-in-the-Loop

ChancenFinder operates as an assistant rather than an autonomous job applicant.

The application may generate personalised recruiter outreach drafts, but it must not independently:

- Send emails.
- Send LinkedIn messages.
- Submit job applications.

All communications require human review and approval. Messages are sent manually by the user.

## Technology Stack

| Technology | Purpose | Status |
| --- | --- | --- |
| Python 3.12 | Programming language | Configured |
| PyCharm | Development environment | Configured |
| Git | Version control | Configured |
| GitHub | Remote repository | Configured |
| Ollama | Local LLM inference | Installed |
| SmolLM2 1.7B | Initial AI model | Installed |
| FastAPI | Backend API framework | Planned |
| Pydantic | Data validation | Planned |
| LangGraph | AI agent orchestration | Planned |
| SQLite | Initial database | Planned |
| PostgreSQL | Future database | Planned |
| Apify | Job post retrieval | Planned |
| Gmail API | Email integration | Planned |
| Calendar API | Calendar integration | Planned |

## Security and Privacy

The following files are excluded from version control:

- `.env`
- `config/candidate_profile.json`
- `config/search_preferences.json`
- API credentials and authentication tokens
- Local databases
- Virtual environments
- IDE configuration files

Generic configuration templates are included in the repository.

Personal information and authentication credentials must not be hardcoded into the application or committed to GitHub.

## Running the Application

Activate the Python virtual environment:

```bash
source .venv/bin/activate
```

Run the application:

```bash
python -m app.main
```

## Development Roadmap

- [x] Development environment setup
- [x] Python virtual environment
- [x] Git and GitHub configuration
- [x] Initial application package structure
- [x] Local LLM installation and testing
- [x] Configurable candidate profiles
- [x] Configurable search preferences
- [ ] Configuration loading and validation
- [ ] Model-independent LLM interface
- [ ] Ollama integration
- [ ] Apify integration
- [ ] Job data extraction
- [ ] Job evaluation
- [ ] Duplicate detection
- [ ] Persistent database
- [ ] Job search report generation
- [ ] AI agent orchestration
- [ ] FastAPI backend
- [ ] Gmail integration
- [ ] Calendar integration
- [ ] iPhone Shortcut integration
- [ ] User interface
- [ ] Multi-user support
- [ ] Cloud deployment

## Project Status

Under active development.

The initial application structure, development environment and configuration files have been established. Integration with AI models and external services is the next development phase.