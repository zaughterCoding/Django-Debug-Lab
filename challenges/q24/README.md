# 24 · Daily Sales

Medium · 5–10 min

## Issue

sales() returns {lines, units} for paid orders only. Count each line once and sum its quantity. Both numbers must be zero when there are no sales.

## Reproduce

From the repository root run `python practice.py 24`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 24 -v`.
