# LabQueue | Release tickets

The clients depend on the routes, status codes and fields below. Preserve existing tests, signatures and schema. Work inside `labqueue/` and add tests in `tests/test_yourname.py`. No third-party packages. Assume sequential requests. Authentication, concurrency and deployment are out of scope.

## Contract shared by all three tickets

The existing workshops are `etl` (2 seats) and `logs` (1 seat). Workshop codes are case-sensitive. For all three routes an unknown workshop returns 404 with `{"error":"unknown_workshop"}` before checking the attendee. A failed request leaves the database unchanged.

POST and DELETE take a JSON object with an ASCII string field named `attendee`. Trim leading and trailing whitespace and lowercase the name. Keep internal spaces. Use this canonical name in all responses, storage, and lookups. Missing, non-string and blank values give 400 with `{"error":"invalid_attendee"}`. You can assume any supplied strings are ASCII.

## LQ-41 · A retry or second workshop changes a booking

**POST /workshops/{code}/registrations**

A new booking returns 201 and consumes a seat if one is available. Otherwise it joins the end of the workshop's waitlist. A retry for the same person in the same workshop returns 200 and their current state, without consuming another seat or changing their position. A person may belong to several workshops independently.

| Request in order | Status | Response |
|---|---:|---|
| POST logs for `" Jo "` | 201 | `{"attendee":"jo","state":"confirmed"}` |
| POST logs for `"jo"` | 200 | `{"attendee":"jo","state":"confirmed"}` |
| POST logs for `"Pat"` | 201 | `{"attendee":"pat","state":"waiting"}` |
| POST etl for `"pat"` | 201 | `{"attendee":"pat","state":"confirmed"}` |

## LQ-42 · An empty seat stays empty

**DELETE /workshops/{code}/registrations**

Cancel only the specified workshop booking. Missing booking returns 404 with `{"error":"not_registered"}`. On success, delete the registration and return 200. If a confirmed attendee leaves, promote the oldest waiting attendee in that workshop, if any. Arrival order is increasing registration ID. The promotion must be visible on subsequent requests and part of the same transaction as the cancellation.

A waiting attendee leaving does not trigger a promotion. Someone who re-registers after cancellation gets a new place in line. For the example above, cancelling Jo from logs returns:

```json
{"cancelled":"jo","promoted":"pat"}
```

Use JSON null (Python None) for `promoted` when nobody was promoted.

## LQ-43 · Add an instructor headcount

**GET /workshops/{code}/summary**

Return 200 with the five fields below. Count only confirmed bookings against capacity. List canonical waiting names in arrival order. Empty workshops have zero confirmed and an empty waitlist. GET must leave the data unchanged.

Example for etl after four new registrations in order, Jo, Pat, Zoe and Amy:

```json
{
  "workshop": "etl",
  "capacity": 2,
  "confirmed": 2,
  "available": 0,
  "waitlist": ["zoe", "amy"]
}
```

## Done when

- The supplied tests pass with no changes to their expectations.
- Two new tests cover distinct edge cases. At least one should verify state through a later API request.
- You can explain how your change keeps different workshops independent.
