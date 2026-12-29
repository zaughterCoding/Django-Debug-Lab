# 27 · Member Registration

Medium · 5–10 min

## Issue

POST /api/ with JSON name and email. Return the saved profile with its id, name, email and bio, status 201. Report invalid emails under email with 400. Never persist invalid input.

## Reproduce

From the repository root run `python practice.py 27`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 27 -v`.
