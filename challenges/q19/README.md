# 19 · Staff Directory

Easy · 3–5 min

## Issue

directory() lists staff emails by name A–Z ignoring ASCII case, breaking ties by ascending id.

## Reproduce

From the repository root run `python practice.py 19`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 19 -v`.
