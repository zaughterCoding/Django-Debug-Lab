# 30 · Credit Transfer

Hard · 10–15 min

## Issue

transfer(source_id, target_id, amount) moves positive credits between different existing members. Reject insufficient funds with ValueError. Propagate a credit failure and leave both balances unchanged. The tests simulate an outage.

## Reproduce

From the repository root run `python practice.py 30`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 30 -v`.
