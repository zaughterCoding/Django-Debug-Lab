# B · Trail Shop

Mock · 45–60 min

## Issue

A shopping cart sometimes bills the wrong amount or loses inventory after a failed checkout.

### Reproduce and verify

1. Start with an open order. POST /api/ with JSON {"order":1,"product":2,"quantity":2} using existing ids. Return 201 for a new line and 200 on subsequent additions of the same product. Keep one line with the combined quantity. Adding does not reserve stock.
2. POST /api/ with {"order":1,"checkout":true}. Check the entire order against current stock. On success deduct each line exactly once, mark the order paid and return 200. A new line or another checkout on a paid order returns 409.
3. Try two products and reduce the stock of the second after adding it. A failed checkout must leave the order open with all stock and lines unchanged.

### Contract

All successes return {"units":2,"cents":650} for two units at 325 cents. Both totals cover the whole cart. A missing order or product returns 404. An empty checkout or insufficient checkout stock returns 409. Adding requires a positive JSON integer quantity, otherwise return 400.

## Reproduce

From the repository root run `python practice.py B`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py), [cart.py](cart.py). Verify the whole exercise with `python practice.py B -v`.
