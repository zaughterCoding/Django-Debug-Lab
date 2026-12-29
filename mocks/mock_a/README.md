# A · Tidepool Journal

Mock · 45–60 min

## Issue

Editors report missing drafts, inconsistent author details and edits that appear to work but disappear on reload.

### Reproduce and verify

1. Create two members. Send POST /api/ with X-Editor set to a member id and JSON {"title":"  Low tide ", "body":"Sea glass"}. Expect 201, a saved draft and the representation below.
2. PATCH /api/ with the same header and JSON {"id":1,"published":true}. Use the id returned at creation. Return 200 and persist the edit. A different editor receives 403. An unknown post id returns 404.
3. GET /api/ without a header returns an array of published posts only, newest id first.

### Contract

All representations contain exactly {"id":1,"title":"Low tide","body":"Sea glass","published":false,"author":{"id":1,"name":"Ari"}}. Never expose email. The server sets the author and initial publication state. Missing or unknown editor returns 401 on writes. Missing, blank or non-text titles on creation return 400. Body defaults to empty text. Publication flags on edits must be JSON booleans. Invalid edits leave the old state intact.

## Reproduce

From the repository root run `python practice.py A`. Read the first failing assertion in [test_api.py](test_api.py) and follow the input into the implementation. All database fixtures are disposable.

## Acceptance

Keep the public interfaces and tests unchanged. Edit [views.py](views.py), [services.py](services.py). Verify the whole exercise with `python practice.py A -v`.
