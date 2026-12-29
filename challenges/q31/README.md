# 31 · Check-in Window

Hard · 10–15 min

## Issue

allowed(deadline, now) receives an ISO timestamp with UTC offset and an aware datetime. Accept check-in through the exact deadline. Reject a timestamp without an offset with ValueError. Compare instants across zones.

## Reproduce

From the repository root run `python practice.py 31`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 31 -v`.
