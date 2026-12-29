# 14 · Reading Archive

Easy · 3–5 min

## Issue

archive(pk) removes a post from the active feed but keeps it and all comments for audit. Repeating the operation is safe.

## Reproduce

From the repository root run `python practice.py 14`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 14 -v`.
