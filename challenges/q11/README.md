# 11 · Account Desk

Easy · 3–5 min

## Issue

Call enroll(name, email) with valid text. Save a single member with a trimmed name and return its assigned id. Different addresses may share a name.

## Reproduce

From the repository root run `python practice.py 11`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 11 -v`.
