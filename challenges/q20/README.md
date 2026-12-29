# 20 · Order History

Medium · 5–10 min

## Issue

page(number, size) receives positive integers. Return (ids, pages) for newest ids first, starting at page 1. Empty data has zero pages. Beyond the last page, retain the page count.

## Reproduce

From the repository root run `python practice.py 20`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 20 -v`.
