# 09 · Release Desk

Easy · 3–5 min

## Issue

POST a form title to /api/. Create a published post and return 201 with a JSON object containing published=true. A blank title returns 400.

## Reproduce

From the repository root run `python practice.py 09`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 09 -v`.
