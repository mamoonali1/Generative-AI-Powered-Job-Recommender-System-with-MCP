Generative AI-Powered Job Recommender System (with MCP)

A resume-to-recommendation pipeline that uses Generative AI and the Model Context Protocol (MCP) to analyze a candidate's resume, surface skill/certification gaps, extract keywords, and pull matching live job listings from LinkedIn and Indeed via Apify.

Features
- Resume Analysis: Parses an uploaded resume and identifies missing skills or certifications against target roles
- Keyword Extraction: Pulls out the key terms/skills that describe the candidate's background
- MCP-Based Tooling: Exposes resume analysis and job-search capabilities as MCP tools, callable by any MCP-compatible client
- Live Job Retrieval: Fetches real, current job listings from LinkedIn and Indeed using Apify actors
- Personalized Recommendations: Matches extracted keywords/skills against live listings to rank relevant roles
- Generative AI Core: Uses an LLM to reason over resume content and generate improvement suggestions

Architecture
Resume Upload → Resume Parser → Keyword/Skill Extraction (LLM) → Skill Gap Analysis (LLM)
                                                              ↓
                                        MCP Server (tools: analyze_resume, search_jobs, etc.)
                                                              ↓
                                   Apify Actors → LinkedIn + Indeed Job Listings
                                                              ↓
                                        Ranked, Personalized Job Recommendations

Modules
- `mcp_server.py` — MCP server exposing the project's tools (resume analysis, job search) over the Model Context Protocol
- `app.py` — Application entry point / client that drives the pipeline end-to-end
- `src/` — Core logic (resume parsing, LLM prompts, Apify integration, recommendation logic)

> Note: exact module boundaries inside `src/` aren't confirmed here — fill in this section with the real submodule names once you're editing this in your repo.

📋 Prerequisites
- Python (version pinned in `.python-version`)
- [uv](https://github.com/astral-sh/uv) for dependency management (repo includes `pyproject.toml` + `uv.lock`)
- An Apify account and API token (for LinkedIn/Indeed scraping actors)
- An LLM provider API key (e.g., OpenAI, Groq, or whichever provider the project uses)

🚀 Installation
1. Clone the repository
```
git clone https://github.com/mamoonali1/Generative-AI-Powered-Job-Recommender-System-with-MCP.git
cd Generative-AI-Powered-Job-Recommender-System-with-MCP
```

2. Install dependencies with uv
```
uv sync
```
(Or, if you prefer pip: `pip install -r requirements.txt`)

3. Configure environment variables
```
cp .env.example .env
# then edit .env with your API keys
```

⚙️ Configuration
Edit your `.env` file with:
```
# LLM provider
LLM_API_KEY=your_llm_api_key_here
LLM_MODEL=your_model_name_here

# Apify (job scraping)
APIFY_API_TOKEN=your_apify_token_here

# App
HOST=0.0.0.0
PORT=8000
```
> Replace these with the actual variable names used in `app.py` / `mcp_server.py` — confirm against the code before publishing.

🎯 Usage
Run the MCP server
```
python mcp_server.py
```

Run the main app
```
python app.py
```

Once running, connect an MCP-compatible client (e.g., Claude Desktop, or your own MCP client) to the server to invoke the resume analysis and job search tools.

🐍 Example Usage (conceptual)
```python
# Pseudocode — adapt to your actual tool names/signatures
result = mcp_client.call_tool(
    "analyze_resume",
    {"resume_path": "resume.pdf"}
)

print(result["missing_skills"])
print(result["keywords"])

jobs = mcp_client.call_tool(
    "search_jobs",
    {"keywords": result["keywords"], "sources": ["linkedin", "indeed"]}
)

for job in jobs:
    print(job["title"], job["company"], job["url"])
```

🔌 MCP Tools (fill in with your real tool names)
| Tool | Description |
|---|---|
| `analyze_resume` | Extracts skills/keywords from a resume and flags gaps |
| `search_jobs` | Queries LinkedIn/Indeed via Apify for matching listings |
| `recommend_jobs` | Ranks and returns personalized job recommendations |

📝 Project Structure
```
Generative-AI-Powered-Job-Recommender-System-with-MCP/
├── src/                  # Core logic (parsing, LLM prompts, Apify integration)
├── app.py                # Main application entry point
├── mcp_server.py         # MCP server exposing project tools
├── pyproject.toml        # Project metadata & dependencies (uv)
├── requirements.txt      # Pip-compatible dependency list
├── uv.lock               # Locked dependency versions
├── .python-version       # Pinned Python version
└── README.md
```
