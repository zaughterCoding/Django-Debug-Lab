# 17 · Dispatch Board

Medium · 5–10 min

## Issue

visible(statuses) returns order ids in ascending order. An empty list hides cancelled orders. A nonempty list includes exactly those statuses, even cancelled.

## Reproduce

From the repository root run `python practice.py 17`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 17 -v`.
