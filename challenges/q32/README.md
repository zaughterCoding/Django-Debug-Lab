# 32 · Refund Receipt

Medium · 5–10 min

## Issue

refund(subtotal, damaged) uses integer cents. Damaged items receive a full refund. Otherwise withhold 10% rounded half up to a cent. Never use fractional cents.

## Reproduce

From the repository root run `python practice.py 32`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 32 -v`.
