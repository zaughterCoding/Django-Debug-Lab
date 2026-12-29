# 13 · Receiving Dock

Easy · 3–5 min

## Issue

receive(item, count) adds a positive delivery to stock and persists it. Never change the catalog price. The caller supplies a saved Product.

## Reproduce

From the repository root run `python practice.py 13`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 13 -v`.
