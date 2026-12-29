# 01 · Field Notes

Easy · 3–5 min

## Issue

POST /api/ with a JSON object containing title and body. Return 201 and the saved id and title. Reject malformed JSON or missing text with 400 and no write.

## Reproduce

From the repository root run `python practice.py 01`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 01 -v`.
