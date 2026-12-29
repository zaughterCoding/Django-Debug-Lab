# 10 · Reading Panel

Medium · 5–10 min

## Issue

GET /api/ returns the only article as {title, author, wordCount}. Author is either null or an object with only name. Count words separated by whitespace.

## Reproduce

From the repository root run `python practice.py 10`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 10 -v`.
