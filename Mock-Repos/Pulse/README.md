# Pulse | 60-minute repository exercise

An instructor's dashboard sometimes shows a workshop lab going backward from ready to starting. A second instructor sees data from a rejected upload. Resolve both reports and implement a historical dashboard view.

The supplied tests use an in-process API. Each API instance starts empty. Use `py -3 -m unittest -v` for the full suite. **Six existing tests should pass and six ticket tests should fail** on the starter. The optional command `py -3 -m pulse` replays a short example in a fresh process. Keep public interfaces and supplied tests intact. Add your own tests if time allows.

### Get to the first failure quickly

Run one ticket command, open its failing assertion, and follow that request into the code. If helpful, give your assistant the failure and ask “Show me the shortest call path from this assertion to the place that decides the result. Which assumption would you check first? Cite the functions.” Verify the explanation in the code and test only that ticket while editing.

## P1 · Late events

`py -3 -m unittest -v tests.test_tickets.LateEvents`

GET /workshops/{workshop}/labs/{lab} should return the event with the greatest timestamp for that lab in that workshop, across all accepted batches. Equal timestamps use the last received event. Preserve older events for historical views. A missing lab returns 404 with `{"error":"missing_lab"}`. Keep the existing 200 payload shape.

## P2 · Rejected batches

`py -3 -m unittest -v tests.test_tickets.Batches`

POST /workshops/{workshop}/events takes a nonempty list of events. If the container is invalid or empty, return 400 with `{"error":"invalid_batch"}`. Each event is a dictionary with the following fields. Ignore extra fields.

- **lab** is a nonblank string. Trim outer whitespace and preserve case.
- **at** is a nonnegative integer. Reject booleans, floats and numeric strings.
- **state** is exactly "ready", "starting" or "failed".

Reject the entire batch on the first invalid event. Return 400 with `{"error":"invalid_event","index":i}`, where i is its zero-based position. Keep all prior accepted events unchanged. A valid batch of n rows returns 202 with `{"accepted":n}`. Include repeated events in the count.

## P3 · Instructor report

`py -3 -m unittest -v tests.test_tickets.Reports`

GET /workshops/{workshop}/report accepts an optional keyword argument `through`. Assume either None (all history) or a nonnegative integer. Include only events timestamped at or before that cutoff. Pick one event per lab using the same rules as P1. A lab with only later events does not appear. Reads must leave subsequent queries unchanged.

Return 200 and a dictionary with exactly these keys.

| Key | Value |
|---|---|
| total | Number of labs present at the cutoff |
| ready | Number of those labs in state ready |
| attention | Python-sorted list of lab names in starting or failed state |

For a workshop with no eligible events, return 200 with `{"total":0,"ready":0,"attention":[]}`. Workshops are independent. No provisioning or persistence across restarts is required.

## Finish

Run `py -3 -m unittest -v` again. Note which tests pass, any changes you would revisit, and which assistant suggestion you verified. A useful stretch goal is one test where the original symptom would have been visible only on a later request.
