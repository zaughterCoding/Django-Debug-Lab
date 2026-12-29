# 03 · Product Window

Easy · 3–5 min

## Issue

GET /api/?limit=2 returns the first two product names in insertion order. The default is 3. Reject non-integers and limits outside 1–10 with 400.

## Reproduce

From the repository root run `python practice.py 03`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 03 -v`.
