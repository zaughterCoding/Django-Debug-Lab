# 21 · Discussion Thread

Medium · 5–10 min

## Issue

add(post_id, text) accepts an integer post id. Return the saved comment, or None if the post is missing. Trim the text.

## Reproduce

From the repository root run `python practice.py 21`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 21 -v`.
