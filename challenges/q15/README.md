# 15 · Invite Queue

Hard · 10–15 min

## Issue

POST /api/ accepts a form email. Trim and lowercase it. A missing or blank email returns 400. A duplicate returns 409 without modifying the member. A new email returns 201.

## Reproduce

From the repository root run `python practice.py 15`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 15 -v`.
