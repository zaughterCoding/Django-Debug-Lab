# 26 · Review Box

Medium · 5–10 min

## Issue

POST JSON to /api/ with rating from 1 to 5 and a nonblank text. Return 201 with normalized values. Return 400 and field errors on invalid input.

## Reproduce

From the repository root run `python practice.py 26`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 26 -v`.
