# 12 · Member Lookup

Easy · 3–5 min

## Issue

GET /api/<pk>/ returns the matching member name. Unknown ids return 404 with a JSON error field.

## Reproduce

From the repository root run `python practice.py 12`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 12 -v`.
