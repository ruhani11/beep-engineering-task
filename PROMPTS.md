# AI Prompt Log — Beep Engineering Backend Assessment

Repository: https://github.com/ruhani11/beep-engineering-task

AI tool: ChatGPT. The hiring task explicitly permits AI assistance.

I supplied the hiring instructions and starter repository to ChatGPT, which helped analyze the bugs and generate candidate code. I then followed a staged workflow, applied changes locally, ran tests, checked API responses, and committed and pushed the changes myself. The prompts below record that workflow; the terminal outputs and follow-up questions were also shared with ChatGPT. This is not a complete verbatim chat transcript.

## 1. Repository analysis

```text
Act as a senior Python backend engineer and review the following repository:

GitHub: https://github.com/ruhani11/beep-engineering-task

This is a starter repository provided for the Beep Engineering hiring assessment. I have selected the Backend track.

1. Read README.md and ISSUE.md carefully.
2. Analyze the repository structure and the existing functions in jobfeed/feed.py.
3. Examine the supplied tests and the structure of data/jobs.json.
4. Explain the expected behavior of each function.
5. Identify the existing bugs and potential edge cases.
6. Explain the backend implementation requirements mentioned in ISSUE.md.

Constraints:
- Do not modify any files yet.
- Do not change the supplied tests or existing function signatures.
- Avoid unnecessary complexity and overengineering.
- Base your findings on the actual repository code, not assumptions.

Provide a concise repository analysis, identified issues, and a step-by-step implementation plan.
```

## 2. Root cause analysis

```text
Continue analyzing the Beep Engineering Backend assessment repository:

GitHub: https://github.com/ruhani11/beep-engineering-task

I successfully installed pytest in a Python 3.14 virtual environment and executed:

python -m pytest -q

Actual results: 3 failed in 0.16s.

Failure 1:
test_city_aliases_ignore_case
normalize_city("Bangalore")
Expected: "Bengaluru"
Actual: "Bangalore"

Failure 2:
test_min_years_takes_the_lowest_number
min_years("0-2 yrs")
Expected: 0
Actual: 2

Failure 3:
test_dedupe_ignores_case_and_tracking_params
Expected duplicate count: 1
Actual duplicate count: 2

Based on these results:

1. Identify the exact root cause of each failure in jobfeed/feed.py.
2. Recommend minimal, maintainable code fixes.
3. Explain how each proposed fix resolves the underlying issue.
4. Evaluate the trade-off between filtering fresher jobs before and after deduplication.
5. Identify any potential regressions or hidden-test edge cases.

Constraints:
- Do not modify any files yet.
- Do not change the supplied tests or existing function signatures.
- Do not hardcode solutions for individual test cases.
- Avoid unnecessary changes and overengineering.
```

## 3. Fix the supplied tests

```text
Implement the approved bug fixes in the Beep Engineering Backend assessment repository.

GitHub: https://github.com/ruhani11/beep-engineering-task

Modify jobfeed/feed.py as follows:

1. normalize_city():
   Make city alias lookup case-insensitive and handle surrounding whitespace.

2. min_years():
   Return the minimum extracted integer instead of the last number. Preserve existing fresher and internship handling.

3. dedupe():
   Use normalized company, title and city as the duplicate key. Preserve the first occurrence, input order and original job details.

4. fresher_feed():
   Filter fresher-eligible jobs before deduplication to prevent eligible listings from being discarded by non-eligible duplicates.

Constraints:
- Do not modify tests/test_feed.py or data/jobs.json.
- Preserve all existing function names and signatures.
- Do not introduce external dependencies.
- Keep load() and is_fresher() unchanged.
- Do not implement search or the HTTP API yet.

Provide the complete updated jobfeed/feed.py, explain the changes briefly, and provide the command to verify the original tests.
```

## 4. Implement search

```text
Continue implementing the Beep Engineering Backend assessment.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main
Latest commit: acb10bc

The core bugs have been fixed and pushed to GitHub. All three original tests are passing.

Implement the following function in jobfeed/feed.py, as required by ISSUE.md:

def search(jobs, city=None, role_contains=None, fresher_only=True):

Requirements:
1. Support case-insensitive city filtering, including city aliases.
2. Support case-insensitive substring matching against job titles.
3. Apply city and role filters together when both are provided.
4. Return fresher-eligible jobs by default.
5. Include all experience levels when fresher_only=False.
6. Reuse existing normalization, eligibility and deduplication functions.
7. Preserve eligibility filtering before deduplication for fresher results.
8. Sort results by posted_on in descending order (newest first).
9. Return an empty list when no jobs match.
10. Do not mutate the original input data.

Constraints:
- Preserve all existing function names and signatures.
- Do not modify the original tests or dataset.
- Do not introduce external dependencies.
- Avoid overengineering.
- Do not implement the HTTP API yet.
- Do not push changes to GitHub.

Provide:
1. The search function to append to jobfeed/feed.py.
2. A brief explanation of the implementation.
3. Time and space complexity.
4. Commands and examples for local verification.
```

## 5. FastAPI implementation

```text
Continue implementing the Beep Engineering Backend assessment.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main

The core bugs have been fixed and the search() function has been implemented.

Build a lightweight FastAPI application in main.py that exposes the existing search functionality.

Requirements:
1. Implement GET /jobs.
2. Accept optional query parameters: city, q and fresher_only.
3. Map q to the role_contains argument in search().
4. Default fresher_only to True.
5. Return matching jobs as a JSON array, sorted newest first.
6. Resolve the dataset path reliably regardless of the current working directory.
7. Return HTTP 200 with an empty array when no jobs match.
8. Provide automatic Swagger API documentation.
9. Add a requirements.txt file containing the required dependencies.

Constraints:
- Reuse the existing business logic in jobfeed/feed.py.
- Do not duplicate filtering logic inside the API.
- Do not modify the original tests or dataset.
- Do not introduce databases, authentication, caching or unnecessary architecture.
- Do not push changes to GitHub.

Provide the complete main.py, requirements.txt, PowerShell installation and server startup commands, and example API requests for local verification.
```

## 6. Additional automated tests

```text
Continue the Beep Engineering Backend assessment.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main

The FastAPI backend has been implemented and manually verified.

Actual local verification results:
- GET /jobs: 176 jobs.
- GET /jobs?city=Pune&q=analyst: J156, Data Analyst.
- GET /jobs?fresher_only=false: 231 jobs.
- GET /jobs?city=InvalidCity: empty results.
- Swagger UI: working.
- Original tests: 3 passed.

Create additional automated pytest tests in two separate files:

1. tests/test_search.py
   - Case-insensitive city and role filtering.
   - City aliases and whitespace handling.
   - Combined filters.
   - Fresher eligibility.
   - Conflicting duplicate eligibility.
   - Deduplication.
   - Newest-first sorting.
   - Empty input and no matching results.
   - Input immutability.

2. tests/test_api.py
   - Successful GET /jobs request.
   - Combined city and role query parameters.
   - fresher_only=false.
   - Empty results with HTTP 200.
   - Invalid boolean query parameter validation.

Use FastAPI TestClient for endpoint testing.

Constraints:
- Do not modify the three original supplied tests.
- Do not modify the dataset.
- Test behavior rather than implementation details.
- Use small synthetic datasets where appropriate.
- Avoid unnecessary dependencies and excessive tests.
- Do not push changes to GitHub.

Provide the complete test files, any required testing dependencies,
and commands to execute the complete test suite.
Report actual test results if execution is possible.
```

## 7. Final code review

```text
Perform a final engineering code review of my Beep Backend assessment.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main

Verified local results:
- Original baseline: 3 failed.
- Original tests after fixes: 3 passed.
- Additional search tests: 9 passed.
- API tests: 5 passed.
- Complete suite: 17 passed, 1 dependency deprecation warning.
- Required GET /jobs?city=Pune&q=analyst endpoint works.

Review the complete implementation against ISSUE.md.

1. Verify that all backend requirements are satisfied.
2. Verify that the original tests, dataset and function signatures remain unchanged.
3. Identify possible hidden-test edge cases and regressions.
4. Review code readability, correctness and maintainability.
5. Review dependency management and deployment readiness.
6. Evaluate the dependency deprecation warning.
7. Identify any unnecessary implementation or remaining limitations.

Classify findings as critical, minor or optional.

Constraints:
- Do not modify files or push changes.
- Recommend only justified fixes.
- Avoid overengineering.
- Do not claim that unverified hidden tests have passed.
```

## 8. Project documentation

```text
Complete the documentation for my Beep Engineering Backend assessment.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main
Latest reviewed commit: cc8e2bc

The final code review found no critical functional defects.

Verified local results:
- Initial test suite: 3 failed.
- Final test suite: 17 passed, 1 dependency deprecation warning.
- Original tests: 3 passed.
- Additional search tests: 9 passed.
- API tests: 5 passed.
- Original dataset: 325 records, unchanged.
- Default fresher search: 176 jobs.
- All experience levels: 231 deduplicated jobs.
- GET /jobs?city=Pune&q=analyst returns J156.
- Swagger UI works locally.

Tasks:

1. Create NOTES.md with a maximum of 10 lines, including:
   - What was broken.
   - Implemented fixes.
   - Why eligibility filtering precedes deduplication.
   - Search and FastAPI implementation.
   - What was deliberately excluded or discarded.
   - Actual test results and remaining limitations.

2. Update README.md with:
   - Project overview and selected Backend track.
   - Features and repository structure.
   - Python virtual environment setup.
   - Dependency installation.
   - Test execution commands.
   - FastAPI server startup.
   - API parameters and example requests.
   - Verified test results.
   - Implementation decisions and limitations.
   - Render deployment instructions.

Constraints:
- Keep documentation concise, professional and factual.
- NOTES.md must not exceed 10 lines, including the heading.
- Do not claim that hidden tests have passed.
- Do not claim deployment has been completed.
- Do not modify the business logic, original tests or dataset.
- Do not push changes to GitHub.

Provide complete contents for README.md and NOTES.md.
```

## 9. Render deployment guidance

```text
Prepare the completed Beep Engineering Backend assessment for deployment on Render.

Repository: https://github.com/ruhani11/beep-engineering-task
Branch: main
Latest commit: f92d0bf

Current status:
- All 17 automated tests pass.
- FastAPI endpoints have been verified locally.
- README.md and NOTES.md are complete.
- Dependency versions are pinned.
- Git working tree is clean.
- Local Python version is 3.14.2.

Provide:
1. Render Web Service configuration.
2. Build and start commands.
3. Python runtime configuration.
4. Environment variables, if required.
5. Free-tier deployment considerations.
6. Steps to verify the deployed API and Swagger documentation.
7. Troubleshooting steps for potential deployment errors.

Constraints:
- Do not modify the existing business logic.
- Do not introduce unnecessary infrastructure.
- Do not claim successful deployment until the live URL is verified.
```

## 10. Prepared final deployment verification prompt

This prompt was prepared for post-deployment checking. It should be counted as a prompt used only if it was actually sent in the deployment chat.

```text
Perform a final verification of my Beep Engineering Backend assessment.

GitHub repository:
https://github.com/ruhani11/beep-engineering-task

Live Render deployment:
https://beep-engineering-task.onrender.com/

Branch: main
Expected deployed commit: f92d0bf

A previous live deployment returned incorrect job counts and a different JSON response structure. I have attempted to correct the deployment.

Independently verify the following:

1. Compare the committed main.py and jobfeed/feed.py with the live API behavior.
2. Verify the following endpoints using actual HTTP requests:

   GET /jobs
   Expected: 176 jobs returned as a JSON array.

   GET /jobs?fresher_only=false
   Expected: 231 deduplicated jobs.

   GET /jobs?city=Pune&q=analyst
   Expected: J156, Data Analyst, Acme Labs.

   GET /jobs?city=Bangalore
   Expected: 24 jobs.

   GET /jobs?q=analyst
   Expected: 15 jobs.

   GET /jobs?city=InvalidCity
   Expected: HTTP 200 with an empty JSON array.

   GET /jobs?fresher_only=invalid
   Expected: HTTP 422.

3. Verify Swagger documentation and OpenAPI schema.
4. Verify that results are deduplicated and sorted newest first.
5. Verify that NOTES.md contains no more than 10 lines.
6. Confirm that the original tests and dataset remain unchanged.
7. Check whether the repository satisfies all requirements in ISSUE.md.
8. Identify any remaining deployment discrepancies.

Constraints:
- Do not modify any files or push changes.
- Do not assume deployment success without actual verification.
- A 404 response at the root URL is acceptable because the committed application does not define a root endpoint.
- Do not claim that hidden tests have passed.

Provide a verification table showing expected results, actual results,
HTTP status codes, and PASS/FAIL status.

Conclude with a clear verdict:
READY FOR SUBMISSION or NOT READY FOR SUBMISSION.
```

## Follow-up context and observed results

Additional messages included the original hiring instructions, requests for Git/PowerShell guidance, a pip installation interruption, pytest failure logs, successful test outputs, API response examples, commit/push logs, and deployment troubleshooting. These are summarized here rather than presented as verbatim prompts.

- Initial pytest result: 3 failed.
- After fixing the original bugs: 3 passed.
- Local search and API checks: 176 default results, 231 all-experience results, J156 for Pune + analyst.
- Final local suite: 17 passed, with one Starlette/httpx dependency deprecation warning.
- GitHub: changes were pushed in stages; a reported direct AI push attempt was blocked by permissions, so changes were applied and pushed locally.
- Initial Render check disclosed a mismatch: 224 default results, 325 all-experience results, and a count/jobs object rather than the expected JSON array. The deployment needed correction and re-verification.
- Hidden tests were not available and are not claimed to have passed.

