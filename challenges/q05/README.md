# 05 · Supplier Portal

Medium · 5–10 min

## Issue

POST /api/ accepts a name via either a multipart form or JSON. Trim it and return 201 with name. Reject empty names, non-text values and invalid JSON with 400.

## Reproduce

From the repository root run `python practice.py 05`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 05 -v`.
