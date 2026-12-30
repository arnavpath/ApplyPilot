# ApplyPilot – Agentic AI Job Application Assistant

ApplyPilot is an AI-powered job discovery and application automation system designed to streamline the job application process through semantic search, structured resume extraction, LLM-based eligibility evaluation, and planned agentic browser automation.

## Features

### Implemented

- Job retrieval through the Adzuna Jobs API.
- Semantic job search using Sentence Transformers.
- Persistent vector storage using ChromaDB.
- PDF resume parsing and text extraction.
- LLM-powered candidate information extraction.
- Structured candidate profiles using Pydantic.
- Candidate-job compatibility and eligibility evaluation.
- Identification of matching skills, missing skills, and qualifications requiring confirmation.

### Upcoming

- Playwright MCP integration.
- LangChain-based agent orchestration.
- Automated career portal navigation.
- Intelligent application form filling.
- Automated resume uploads.
- Human-in-the-loop application approval and submission.
- Application tracking and duplicate prevention.
- Performance benchmarking.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Groq API | LLM inference |
| GPT-OSS-120B | Resume extraction and job evaluation |
| Sentence Transformers | Embedding generation |
| all-MiniLM-L6-v2 | Semantic embedding model |
| ChromaDB | Vector database |
| Pydantic | Structured data validation |
| LangChain | Embedding and vector store integration |
| PyPDF | PDF resume extraction |
| HTTPX | API communication |
| Adzuna API | Job retrieval |
| Playwright MCP (Planned) | Browser automation |

## System Architecture

```mermaid
flowchart TD
    A[User Input: Role and Country] --> B[Adzuna Jobs API]
    B --> C[Job Listings]
    C --> D[MiniLM Embeddings]
    D --> E[ChromaDB]
    E --> F[Semantic Job Retrieval]

    G[Resume PDF] --> H[PDF Text Extraction]
    H --> I[Groq LLM]
    I --> J[Pydantic Candidate Profile]

    F --> K[LLM Eligibility Evaluation]
    J --> K

    K --> L[Job Shortlisting]
    L -.-> M[LangChain Agent - Planned]
    M -.-> N[Playwright MCP - Planned]
    N -.-> O[Application Form Filling]
    O -.-> P[User Approval]
    P -.-> Q[Application Submission]
```

## Project Structure

```text
ApplyPilot/
├── main.py
├── details.py
├── Pipfile
├── Pipfile.lock
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/arnavpath/ApplyPilot.git
cd ApplyPilot
```

Install dependencies:

```bash
pip install pipenv
pipenv install
```

## Environment Variables

Create a `.env` file in the project root:

```env
APP_ID=your_adzuna_app_id
APP_KEY=your_adzuna_app_key
GROQ_API_KEY=your_groq_api_key
```

Place your resume PDF in the project directory and update the resume filename in `main.py` if necessary.

## Usage

Run the application:

```bash
pipenv run python main.py
```

Provide your target role and country code:

```text
What role are you targetting? AI Engineer
Which country are you looking for? in
```

The system retrieves relevant job listings, extracts candidate information from the resume, and evaluates compatibility with the retrieved job descriptions.

The current development configuration uses mock job listings for testing without consuming Adzuna API credits.

## Example Evaluation Output

```json
{
  "eligible": false,
  "match_score": 70,
  "matching_skills": [
    "Python",
    "LLMs",
    "RAG"
  ],
  "missing_skills": [
    "LangChain"
  ],
  "reason": "Candidate possesses Python, LLMs, and RAG experience but does not explicitly list LangChain.",
  "requires_confirmation": [
    "LangChain proficiency"
  ]
}
```

This is an illustrative evaluation output. Match scores represent LLM-generated assessments of candidate-job compatibility rather than statistically calibrated hiring probabilities.

## Development Roadmap

- [x] Adzuna API integration
- [x] Job embedding generation
- [x] Persistent vector storage
- [x] Semantic job retrieval
- [x] PDF resume extraction
- [x] Pydantic candidate schema
- [x] LLM-based resume extraction
- [x] Candidate-job eligibility evaluation
- [ ] Playwright MCP integration
- [ ] LangChain agent orchestration
- [ ] Automated application form filling
- [ ] Resume uploading
- [ ] Human-in-the-loop application submission
- [ ] Application tracking
- [ ] Performance benchmarking
- [ ] End-to-end testing on real career portals

## Privacy and Security

API credentials, personal resume files, and local vector databases are excluded from version control.

Resume information is processed through the configured LLM API. Users should review the provider's data handling policies before processing sensitive information.

The planned application automation system will require user approval before submitting applications and will not fabricate missing candidate information.

## Project Status

Actively under development. Semantic job retrieval, structured resume extraction, and LLM-based job evaluation have been tested using mock job listings. Live API testing and browser-based application automation are pending.

## Author

**Arnav Pathela**

GitHub: [arnavpath](https://github.com/arnavpath)
