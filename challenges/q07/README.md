# 07 · Comment Feed

Easy · 3–5 min

## Issue

GET /api/ returns a comments array of objects with only text, in creation order. An empty feed still has the comments key.

## Reproduce

From the repository root run `python practice.py 07`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 07 -v`.
