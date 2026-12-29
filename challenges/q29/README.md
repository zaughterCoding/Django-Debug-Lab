# 29 · Account Settings

Hard · 10–15 min

## Issue

PATCH /api/<pk>/ updates only supplied fields on the existing member. Return the saved profile with 200. Invalid email returns 400 without mutation. A missing member returns 404.

## Reproduce

From the repository root run `python practice.py 29`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 29 -v`.
