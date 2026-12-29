# 04 · Profile Card

Medium · 5–10 min

## Issue

PATCH /api/ with a JSON object. The fixture has one member. Omitted or null bio preserves its value. Empty text clears it. Trim a supplied string and reject other types with 400.

## Reproduce

From the repository root run `python practice.py 04`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 04 -v`.
