# Backend Implementation Notes
- Fresher jobs were missed because experience parsing used the last number; city aliases and duplicate keys were case-sensitive.
- Fixed minimum integer extraction and normalized city aliases, company names and job titles for matching.
- Eligibility now precedes deduplication so an ineligible duplicate cannot discard a valid fresher listing.
- Added search with optional city/title filters, an all-experience toggle and newest-first sorting.
- Exposed search through FastAPI GET /jobs, with automatic Swagger documentation and a working-directory-independent dataset path.
- Kept the first eligible duplicate; avoided URL parsing, databases, caching, authentication and frontend work.
- Preserved all original function signatures, tests and the 325-record dataset; added 14 regression and API tests.
- Local tests: initially 3 failed; finally 17 passed (3 original, 9 search, 5 API), with one httpx/Starlette deprecation warning.
- Assumes valid records, integer-year experience formats and ISO dates; hidden tests and public deployment have not been verified.