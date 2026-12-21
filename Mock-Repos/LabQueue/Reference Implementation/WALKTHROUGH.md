# Reference walkthrough

## 1 · Registration identity

A booking is identified by both workshop and canonical attendee. The database uniqueness constraint already expresses this. Store.find originally ignored the workshop, so a second workshop could return the first workshop's booking. This also allowed a cancellation to delete a booking in the wrong workshop. The fix binds both fields in the lookup. The shared identity function trims and lowercases before any registration or cancellation lookup.

A test with two open seats can miss the wrong state. Fill one workshop before registering the same person in both, then verify a 201 with a different state. Check that a retry of a waiting booking keeps its position.

## 2 · Promotion

A confirmed cancellation releases one seat. After removing that record, scan the workshop's ID-ordered roster for the first waiting row, persist its new state, then stop. A departing waiter frees no seat. The response comes from the row actually promoted. The API's existing database context wraps the whole operation in one transaction.

A misleading implementation can return the right name while leaving that person on the waitlist. Retrying the registration must now return 200 with confirmed status. Cancelling a waiter should leave everybody else's state unchanged.

## 3 · Summary

Read the workshop capacity and roster. Count confirmed rows, subtract that count from capacity and include the waiting names in the existing arrival order. Sorting by name, counting all registrations as occupied seats or promoting during a read breaks the contract.

## Tradeoffs

The reference uses the existing roster helper for clarity. It materializes all rows for a workshop, which costs linear memory in roster size. A larger service could count seats in SQL, fetch only the earliest waiter for promotion and index workshop, state and ID. Concurrent writers would also require a deliberate transaction strategy. Those changes are outside this single-process exercise.

## Debrief

Try a 60-second explanation: describe a symptom, the request that reproduces it, the smallest fix, a plausible but incomplete fix, and the test that distinguishes them. Then explain why a registration retry should preserve queue position.
