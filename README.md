# Beep Engineering Assessment — Backend Track

A lightweight Python job-feed API built on the supplied starter repository. It cleans and searches 325 fictional job listings, returning fresher-eligible opportunities by default.

## Features

- Minimum experience parsing for fresher, internship and integer-year descriptions.
- Case-insensitive city normalization, including aliases such as Bangalore → Bengaluru.
- Duplicate removal using normalized company, title and city.
- Case-insensitive city and job-title filters, with an optional all-experience mode.
- Newest-first JSON responses through FastAPI, with interactive Swagger documentation.

## Repository Structure

```text
beep-engineering-task/
├── data/
│   └── jobs.json
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── tests/
│   ├── test_feed.py
│   ├── test_search.py
│   └── test_api.py
├── .gitignore
├── ISSUE.md
├── NOTES.md
├── README.md
├── main.py
└── requirements.txt
```

## Local Setup

Tested locally with Python 3.14.2. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.

## Run Tests

```powershell
python -m pytest -q
python -m pytest -v
```

The API tests use FastAPI TestClient; no running server is required.

## Start the API

```powershell
python -m uvicorn main:app --reload
```

- Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

## API Endpoint

`GET /jobs` returns a JSON array of deduplicated jobs sorted by `posted_on` in descending order.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `city` | string | omitted | Case-insensitive city filter; aliases supported. |
| `q` | string | omitted | Case-insensitive title substring. |
| `fresher_only` | boolean | `true` | Restrict jobs to those accepting zero or one year of experience. |

The city and title filters are combined when both are supplied. No matches return HTTP 200 with `[]`. An invalid Boolean returns HTTP 422.

### Example Requests

| Request | Verified Result |
| --- | --- |
| `GET /jobs` | 176 fresher jobs |
| `GET /jobs?city=Bangalore` | 24 fresher jobs |
| `GET /jobs?q=analyst` | 15 fresher jobs |
| `GET /jobs?city=Pune&q=analyst` | J156, Data Analyst, Acme Labs |
| `GET /jobs?fresher_only=false` | 231 unique jobs |
| `GET /jobs?city=InvalidCity` | `[]` |

```powershell
curl.exe "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

### Example Response

```json
[
  {
    "id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune",
    "experience": "0-2 yrs",
    "posted_on": "2026-11-13",
    "url": "https://jobs.example.com/156"
  }
]
```

## Verified Test Results

| Suite | Initial | Final |
| --- | ---: | ---: |
| Original supplied tests | 3 failed | 3 passed |
| Search tests | — | 9 passed |
| API tests | — | 5 passed |
| Complete suite | 3 failed | 17 passed |

Final local run:

```text
17 passed, 1 warning in 1.17s
```

The warning is a non-failing Starlette deprecation warning concerning httpx in TestClient.

The original dataset and supplied tests are unchanged. Hidden tests have not been verified.

## Implementation Decisions and Limitations

- Eligibility is evaluated before deduplication, preventing non-fresher duplicates from hiding eligible jobs.
- The first matching occurrence is retained; URL tracking parameters do not affect the duplicate key.
- Search does not mutate input records; the API delegates all business logic to `jobfeed/feed.py`.
- The dataset path is resolved relative to `main.py`, independent of the working directory.
- The solution assumes valid input records, integer-year experience formats and ISO-formatted posting dates. Fractional years, months and malformed records are outside the current scope.
- No database, authentication, caching or frontend is required for the selected Backend track.

## Optional Deployment on Render

1. In the [Render Dashboard](https://dashboard.render.com/), create a Web Service connected to the [GitHub repository](https://github.com/ruhani11/beep-engineering-task).
2. Select the `main` branch, Python runtime and repository root.
3. Choose an appropriate instance plan and configure the following settings:

| Setting | Value |
| --- | --- |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Environment Variable | `PYTHON_VERSION=3.14.2` |
| HTTP Health Check Path (optional) | `/jobs` |

4. Deploy the service and inspect the build and startup logs.
5. Verify `/docs` and `/jobs?city=Pune&q=analyst` at the assigned service URL.

References:
- [Render FastAPI Deployment Guide](https://render.com/docs/deploy-fastapi)
- [Render Python Version Configuration](https://render.com/docs/python-version)

Deployment instructions are provided for reproducibility. Public deployment has not been completed or verified.