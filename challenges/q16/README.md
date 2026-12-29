# 16 · Trail Catalog

Medium · 5–10 min

## Issue

search(term) returns in-stock product names in id order when the name or description contains term, ignoring case. Out-of-stock products stay hidden.

## Reproduce

From the repository root run `python practice.py 16`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 16 -v`.
