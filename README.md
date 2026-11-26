# AI-Powered Multi-Platform Prospect Discovery API

A Python-based REST API that uses AI-powered query understanding and public web search to discover relevant people and businesses across multiple online platforms.

The application converts natural-language queries into structured search queries, collects publicly indexed profile information, extracts relevant prospects, and returns consolidated results in JSON format.

## 1. Project Overview

Finding relevant prospects across multiple platforms manually can be time-consuming.

This project automates the initial prospect discovery process. Users can submit a query such as:

- Football lovers in Washington DC in USA
- Digital marketing agency owners in New York USA
- Startup founders in London UK
- Cricket lovers in Ahmedabad India
- Restaurant owners in Dubai UAE

The system analyzes the query, generates platform-specific search queries, searches publicly indexed web results, extracts relevant profiles, and returns structured prospect information.

## 2. Key Features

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

## 3. Technology Stack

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

## 4. System Architecture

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

## 5. Project Structure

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
├── .env
├── .gitignore
├── requirements.txt
├── LLM_COMPARISON.md
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.x
- Git
- VS Code or another Python IDE
- Backboard API key
- Tavily API key

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-prospect-discovery.git

cd ai-prospect-discovery
```

Replace `YOUR_USERNAME` with your GitHub username.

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

## 7. API Documentation

FastAPI automatically generates interactive API documentation.

| Endpoint | Description |
|---|---|
| `GET /` | Application welcome message |
| `GET /health` | Health check |
| `POST /prospect-discovery` | Discover prospects from a natural-language query |

Interactive documentation:

`http://127.0.0.1:4000/docs`

### POST /prospect-discovery

**Request body:**

```json
{
  "query": "Startup founders in London UK"
}
```

**Sample response:**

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

## 8. Supported Search Platforms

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

## 9. Testing

The application has been tested using five required natural-language queries.

| Test case | Query | Prospects returned |
|---|---|---:|
| 1 | Football lovers in Washington DC in USA | 1 |
| 2 | Digital marketing agency owners in New York USA | 5 |
| 3 | Startup founders in London UK | 6 |
| 4 | Cricket lovers in Ahmedabad India | 4 |
| 5 | Restaurant owners in Dubai UAE | 4 |

**Total candidates returned across the five tests: 20.**

These counts represent results from one test run, not a guarantee of repeatable search results. Public search indexes and ranking can change.

### Running the test script

```bash
py test_all_queries.py
```

### Testing the API

1. Start the FastAPI application.
2. Open `/docs`.
3. Select `POST /prospect-discovery`.
4. Click **Try it out**.
5. Enter a query.
6. Click **Execute**.
7. Inspect the JSON response.

### Caching verification

Repeated requests to the same running application demonstrate cache functionality.

Example terminal output:

```text
CACHE MISS: startup founders in london uk
CACHE STORED: startup founders in london uk

CACHE HIT: startup founders in london uk
```

The current cache is in-memory and resets when the application process restarts.

## 10. LLM Provider Research

A separate comparison of OpenAI, Google Gemini, and Anthropic Claude has been documented.

See:

[LLM_COMPARISON.md](LLM_COMPARISON.md)

The comparison includes:

- Model selection
- Published API pricing
- Estimated token consumption
- Cost per request
- Proposed benchmarking methodology
- Cost optimization strategies

The three shortlisted models have not yet been integrated or benchmarked in this implementation. The current query analyzer uses Backboard.

## 11. Limitations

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

## 12. Privacy and Responsible Data Collection

This project is designed around publicly accessible information.

- No private or restricted platform data is intentionally accessed.
- No authentication or access-control restrictions are bypassed.
- Private contact information is not fabricated.
- Publicly indexed information should be used responsibly and in accordance with applicable privacy laws and platform terms.
- Prospects should be independently verified before business outreach.

## 13. Future Improvements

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
- Deploying the API to a cloud hosting platform.

## 14. Author

**Developed as part of the Python Practical Test – AI-Powered Multi-Platform Prospect Discovery API.**

GitHub: `https://github.com/arushii17`

LinkedIn: `https://www.linkedin.com/in/arushi-bhat-579197287/`

---

*Built with Python, FastAPI, Backboard, and Tavily.*
