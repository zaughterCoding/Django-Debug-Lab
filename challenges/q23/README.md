# 23 · Purchase Search

Hard · 10–15 min

## Issue

find(term) returns unique order ids in ascending order. Match the buyer’s name or any product name by case-insensitive substring. A matching buyer needs no lines.

## Reproduce

From the repository root run `python practice.py 23`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 23 -v`.
