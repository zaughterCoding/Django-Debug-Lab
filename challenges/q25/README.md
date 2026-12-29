# 25 · Warehouse Statement

Hard · 10–15 min

## Issue

statement() returns one row per product with sales on paid orders only. Return product_id, units and cents. Price is in cents per unit. Sort by cents descending then product id ascending.

## Reproduce

From the repository root run `python practice.py 25`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py). Verify the whole exercise with `python practice.py 25 -v`.
