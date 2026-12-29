# 28 · Newsstand

Medium · 5–10 min

## Issue

GET /api/ returns a JSON array of published articles ordered by id. Each row contains id and title only.

## Reproduce

From the repository root run `python practice.py 28`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 28 -v`.
