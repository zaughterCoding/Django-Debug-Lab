# 22 · Buyer Receipts

Medium · 5–10 min

## Issue

receipts(member) returns ids of only this member’s paid orders, newest id first. Buyers can have the same display name.

## Reproduce

From the repository root run `python practice.py 22`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 22 -v`.
