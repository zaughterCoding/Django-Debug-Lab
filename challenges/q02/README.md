# 02 · Access Badge

Easy · 3–5 min

## Issue

GET /api/ reads X-Agent from request headers. Return the trimmed agent. Missing or blank credentials return 401. Query parameters cannot identify a user.

## Reproduce

From the repository root run `python practice.py 02`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 02 -v`.
