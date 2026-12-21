# LabQueue | Workshop operations

**60-minute Python repository exercise** · Independent mock for SDE practice

A training team runs live cloud labs. Instructors report that some attendees lose their booking when they sign up for another workshop. Others stay on the waitlist after seats open. The next lab starts in an hour. Fix those issues and give the instructor a reliable headcount.

## Before starting the timer

Open **this folder** in VS Code. You should see `labqueue/` and `tests/` beside this file. Use Python 3.10 or newer with SQLite support. No package installation, network access, cloud credentials, or server process is required.

In the VS Code terminal on Windows, run:

```powershell
py -3 --version
py -3 -m unittest -v
```

Use `python` or `python3` in place of `py -3` if that launches your interpreter. **Expected baseline: 12 tests, six pass and six fail.** The six failures in test_tickets are intentional. Import errors mean setup is incomplete.

## Start the clock

1. **0–7 min** · Read [TICKETS.md](TICKETS.md). Trace a failing request from its test to the database.
2. **7–22 min** · Fix registration identity. Re-run the ticket checks and the existing behavior suite.
3. **22–37 min** · Fix cancellation and promotion. Check a follow-up request against the same database.
4. **37–50 min** · Implement the summary endpoint.
5. **50–60 min** · Add at least two regression tests in a new file, run everything, and review your changes.

These time blocks are suggested pacing. Move on if blocked and come back. Keep a fresh copy of the starter ZIP to reset. Stop at 60 minutes and record the tests that passed before opening the review download.

## Working with an assistant

For a realistic first pass, use your usual AI assistant in chat mode and make the edits yourself. This project has no built-in AI. If using a separate chat, provide relevant files and failures. Here are three useful prompts:

- “Trace this failing request through the project. Name the functions involved and the data each one passes. Hold off on writing code.”
- “Give me two explanations for this failure and one small test that distinguishes them.”
- “Review my change against the ticket. Which behavior could still be wrong even if the response looks right?”

For the real assessment, follow its on-screen permissions and use only tools explicitly authorized there.

## Fast feedback

```powershell
py -3 -m unittest -v tests.test_existing
py -3 -m unittest -v tests.test_tickets.TicketChecks.test_1_two_workshops
py -3 -m unittest -v
```

Tests call the same API dispatcher as the optional HTTP server. Each test starts with an empty in-memory database, with workshops already configured. To manually try the API, run `py -3 -m labqueue` in one terminal and use a second PowerShell terminal:

```powershell
$url = 'http://127.0.0.1:8765/workshops/etl'
Invoke-RestMethod "$url/registrations" -Method Post -ContentType 'application/json' -Body '{"attendee":"Jo"}'
Invoke-RestMethod "$url/summary"
```

The summary starts at HTTP 501. Restart the server after edits. Restarting clears registrations. Press Ctrl+C to stop.

## Handoff

Keep your changes to the application and your own additional tests. Be ready to explain one cause, one test that catches it, and one suggestion from the assistant you verified or changed. If you want a code review, share your changed files and final test output.
