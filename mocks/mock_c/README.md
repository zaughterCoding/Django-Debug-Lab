# C · Studio Calendar

Mock · 45–60 min

## Issue

A studio coordinator cannot reliably schedule back-to-back sessions. Cancellation and room summaries are also inconsistent.

### Reproduce and verify

1. POST /api/ as a member using X-Member and JSON {"room":"Red","start":"2026-06-01T09:00+00:00","end":"2026-06-01T10:00+00:00"}. Return 201 with id. Accept offset-aware times only. Missing, invalid or non-increasing times return 400.
2. Try another booking in the same room starting at 10:00. Touching intervals are allowed. Any positive overlap with an active booking in that room returns 409, even across different offsets. Other rooms are independent.
3. PATCH /api/ with {"id":1} to cancel. Only the owner can cancel (403 otherwise). Return 200 on success, 409 on repeat and 404 for a missing booking. Writes require a valid X-Member id (401).
4. GET /api/ returns {"rooms":{"Red":1}} counting active bookings by exact room name. Omit empty rooms. Cancelled bookings release their slot.

## Reproduce

From the repository root run `python practice.py C`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py), [schedule.py](schedule.py). Verify the whole exercise with `python practice.py C -v`.
