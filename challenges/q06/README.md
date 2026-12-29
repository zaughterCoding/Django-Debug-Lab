# 06 · Article Desk

Easy · 3–5 min

## Issue

POST /api/ with a form title. Return 201 with article containing exactly id and title. Reject blank titles with 400.

## Reproduce

From the repository root run `python practice.py 06`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 06 -v`.
