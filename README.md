# AI-Powered Multi-Platform Prospect Discovery API

A Python-based REST API that uses AI-powered query understanding and public web search to discover relevant people and businesses across multiple online platforms.

The application converts natural-language queries into structured search queries, collects publicly indexed profile information, extracts relevant prospects, and returns consolidated results in JSON format.

## 1. Project Overview

Finding relevant prospects across multiple platforms manually can be time-consuming.

This project automates the initial prospect discovery process. Users can submit queries such as:

- Football lovers in Washington DC in USA
- Digital marketing agency owners in New York USA
- Startup founders in London UK
- Cricket lovers in Ahmedabad India
- Restaurant owners in Dubai UAE

The system analyzes the query, generates platform-specific search queries, searches publicly indexed web results, extracts relevant profiles, and returns structured prospect information.

## 2. Live Demo

**Live API:** https://ai-prospect-discovery-2z48.onrender.com

**Interactive API Documentation:** https://ai-prospect-discovery-2z48.onrender.com/docs

**Health Check:** https://ai-prospect-discovery-2z48.onrender.com/health

**GitHub Repository:** https://github.com/arushii17/ai-prospect-discovery

The application is deployed using Render.

## 3. Key Features

- **Natural Language Query Understanding:** Extracts audience, interest, location, and target type using an LLM.
- **Multi-Platform Search:** Generates search queries for Google-indexed results from LinkedIn, X, YouTube, Instagram, Facebook, and Threads.
- **Public Contact Discovery:** Generates separate searches for publicly indexed email and WhatsApp business contact information.
- **Profile Extraction:** Identifies supported social profile URLs and extracts profile names and available location information.
- **Relevance Filtering:** Uses keyword and evidence-based checks to filter irrelevant profiles.
- **Location Filtering:** Filters prospects according to the requested geographical location.
- **Duplicate Handling:** Removes duplicate search results and consolidates matching profiles where possible.
- **Caching:** Stores successful query results in memory to reduce repeated API calls.
- **REST API:** Provides a FastAPI endpoint with Pydantic request and response validation.
- **Error Handling:** Handles individual search failures without necessarily terminating the entire discovery process.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Pydantic | Request and response validation |
| Backboard SDK | AI-powered query analysis |
| Tavily | Public web search |
| BeautifulSoup4 | HTML parsing dependency |
| HTTPX | HTTP client dependency |
| Python-dotenv | Environment configuration |
| RapidFuzz | Fuzzy matching dependency |
| Uvicorn | ASGI server |

## 5. System Architecture

The application follows a modular service-based architecture.

```mermaid
flowchart TD
    A[User Query] --> B[FastAPI Endpoint]
    B --> C[Cache Check]
    C -->|Cache Hit| K[JSON Response]
    C -->|Cache Miss| D[LLM Query Analyzer]
    D --> E[Query Generator]
    E --> F[Multi-Platform Search]
    F --> G[Public Search Results]
    G --> H[Relevance Ranking]
    H --> I[Profile Extraction]
    I --> J[Location and Target Filtering]
    J --> L[Duplicate Handling]
    L --> M[Cache Storage]
    M --> K
```

### Processing Workflow

1. The user submits a natural-language query through the API.
2. The application checks whether the query has a cached result.
3. If no cached result exists, the LLM analyzes the query.
4. The query generator creates platform-specific search queries.
5. Tavily retrieves publicly indexed web results.
6. Search results are ranked and deduplicated.
7. The extractor identifies supported social profile URLs.
8. Evidence-based filtering removes profiles that do not sufficiently match the requested audience.
9. Location and target-type filters are applied.
10. The final results are cached and returned as JSON.

## 6. Project Structure

```text
ai-prospect-discovery/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── cache.py
│   │   ├── query_analyzer.py
│   │   ├── query_generator.py
│   │   ├── search_service.py
│   │   ├── prospect_extractor.py
│   │   ├── prospect_ranker.py
│   │   └── discovery_service.py
│   │
│   ├── platforms/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── tests/
│   └── __init__.py
│
├── .gitignore
├── requirements.txt
├── LLM_COMPARISON.md
└── README.md
```

## 7. Installation and Setup

### Prerequisites

- Python 3.x
- Git
- VS Code or another Python IDE
- Backboard API key
- Tavily API key

### Step 1: Clone the repository

```bash
git clone https://github.com/arushii17/ai-prospect-discovery.git

cd ai-prospect-discovery
```

### Step 2: Create a virtual environment

Windows:

```powershell
py -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root.

```env
BACKBOARD_API_KEY=your_backboard_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never commit your actual API keys to GitHub.

### Step 5: Start the application

```bash
py -m uvicorn app.main:app --reload --port 4000
```

The application will be available at:

`http://127.0.0.1:4000`

## 8. API Documentation

FastAPI automatically generates interactive API documentation.

| Endpoint | Description |
|---|---|
| `GET /` | Application welcome message |
| `GET /health` | Health check |
| `POST /prospect-discovery` | Discover prospects from a natural-language query |

**Local documentation:** `http://127.0.0.1:4000/docs`

**Live documentation:** https://ai-prospect-discovery-2z48.onrender.com/docs

### POST /prospect-discovery

**Request body:**

```json
{
  "query": "Startup founders in London UK"
}
```

**Illustrative response:**

```json
{
  "success": true,
  "query": "Startup founders in London UK",
  "total_prospects": 2,
  "prospects": [
    {
      "name": "Example Founder One",
      "location": "London, United Kingdom",
      "social_link": [
        {
          "platform": "LinkedIn",
          "link": "https://www.linkedin.com/in/example-profile-one"
        }
      ]
    },
    {
      "name": "Example Founder Two",
      "location": "London, United Kingdom",
      "social_link": [
        {
          "platform": "X",
          "link": "https://x.com/example-profile-two"
        }
      ]
    }
  ]
}
```

*The response above is illustrative and does not represent verified real prospects.*

## 9. Supported Search Platforms

The query generator currently creates searches targeting the following sources:

| Platform | Search approach |
|---|---|
| Google | General public web search |
| LinkedIn | LinkedIn profile search |
| X | Public X profile search |
| YouTube | Public channel search |
| Instagram | Public profile search |
| Facebook | Public page and profile search |
| Threads | Public Threads profile search |
| Email | Publicly indexed contact information |
| WhatsApp | Public business contact searches |

**Important:** The application uses Tavily to retrieve publicly indexed web results. It does not directly access private platform databases or guarantee that every platform will return results.

Email and WhatsApp are currently search-query categories; they are not separate verified contact-extraction modules in the API response.

## 10. Testing

The application has been tested against the five required natural-language queries:

| Test case | Query |
|---|---|
| 1 | Football lovers in Washington DC in USA |
| 2 | Digital marketing agency owners in New York USA |
| 3 | Startup founders in London UK |
| 4 | Cricket lovers in Ahmedabad India |
| 5 | Restaurant owners in Dubai UAE |

All five queries were submitted to the deployed API through Swagger UI and returned successful HTTP 200 responses.

The number of prospects returned can vary because public search indexes and ranking change over time.

### Testing the API

1. Open the live Swagger documentation.
2. Select `POST /prospect-discovery`.
3. Click **Try it out**.
4. Enter a natural-language query.
5. Click **Execute**.
6. Inspect the JSON response and HTTP status code.

### Running the test script locally

```bash
py test_all_queries.py
```

### Caching verification

Repeated requests to the same running application demonstrate cache functionality.

Example terminal output:

```text
CACHE MISS: startup founders in london uk
CACHE STORED: startup founders in london uk

CACHE HIT: startup founders in london uk
```

The current cache is in-memory and resets when the application process restarts.

## 11. LLM Provider Research

A separate comparison of OpenAI, Google Gemini, and Anthropic Claude has been documented.

See:

[LLM_COMPARISON.md](LLM_COMPARISON.md)

The research covers:

- Model selection
- API pricing
- Estimated token consumption
- Cost per request
- Proposed benchmarking methodology
- Cost optimization strategies

The three shortlisted providers have not been integrated or benchmarked in this implementation. The current query analyzer uses Backboard.

## 12. Deployment

The API is deployed on Render.

| Resource | URL |
|---|---|
| Live application | https://ai-prospect-discovery-2z48.onrender.com |
| Swagger documentation | https://ai-prospect-discovery-2z48.onrender.com/docs |
| Health check | https://ai-prospect-discovery-2z48.onrender.com/health |
| GitHub repository | https://github.com/arushii17/ai-prospect-discovery |

The deployment uses the following commands:

**Build command:**

```bash
pip install -r requirements.txt
```

**Start command:**

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

The Backboard and Tavily API keys are configured as environment variables in the hosting platform.

Note: The free hosting instance may spin down after inactivity, resulting in a delay when the service is accessed again.

## 13. Limitations

The application relies on publicly indexed search results, so some limitations apply:

- Search results may be incomplete or outdated.
- Not all social profiles are publicly indexed.
- Search snippets may not contain sufficient evidence to establish a person's current role or interests.
- Location information may be missing or inconsistent.
- Similar names can cause duplicate-merging errors.
- A matching profile does not guarantee that the person is currently part of the requested audience.
- Publicly indexed contact information is not automatically verified.
- The in-memory cache does not persist across application restarts or share data between multiple worker processes.
- Results can vary depending on search engine indexing and ranking.

The API should therefore be treated as a prospect discovery and candidate identification tool, not a verified contact database.

## 14. Privacy and Responsible Data Collection

This project is designed around publicly accessible information.

- No private or restricted platform data is intentionally accessed.
- No authentication or access-control restrictions are bypassed.
- Private contact information is not fabricated.
- Publicly indexed information should be used responsibly and in accordance with applicable privacy laws and platform terms.
- Prospects should be independently verified before business outreach.

## 15. Future Improvements

Potential improvements include:

- Integrating dedicated platform search modules where permitted APIs are available.
- Improving identity resolution and cross-platform profile matching.
- Adding stronger evidence-based prospect verification.
- Implementing persistent caching with Redis.
- Adding asynchronous parallel search execution.
- Introducing retry policies and request timeouts.
- Adding structured public email and phone extraction with validation.
- Exposing relevance scores and supporting evidence in an extended API response.
- Benchmarking multiple LLM providers using identical test inputs.

## 16. Author

**Developed as part of the Python Practical Test – AI-Powered Multi-Platform Prospect Discovery API.**

GitHub: https://github.com/arushii17

LinkedIn: https://www.linkedin.com/in/arushi-bhat-579197287/

---

*Built with Python, FastAPI, Backboard, and Tavily.*
