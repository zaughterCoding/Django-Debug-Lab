# 18 · Ledger Window

Medium · 5–10 min

## Issue

window(start, end) takes ISO calendar dates. Return the number of dated orders from start through end, including both days. An inverted range returns zero.

## Reproduce

From the repository root run `python practice.py 18`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 18 -v`.
