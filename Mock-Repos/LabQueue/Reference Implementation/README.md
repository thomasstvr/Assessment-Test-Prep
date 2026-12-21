# LabQueue | After the timer

## Check your solution first

Leave the reference folder closed. Copy **checks/test_followup.py** into your own LabQueue **tests** folder. In a terminal at your LabQueue root run:

```powershell
py -3 -m unittest -v tests.test_followup
py -3 -m unittest -v
```

There are eight new checks, for 20 supplied tests in total, plus any you wrote. Use python or python3 if needed. To run the reference separately, open the reference folder as your project root and repeat the second command. It already contains all 20 tests.

## Practice scorecard

This is a self-review rubric, independent of Amazon's scoring.

| Area | Points |
|---|---:|
| Existing behavior · 1 per passing check | 6 |
| Release tickets · 2 per passing check | 12 |
| Follow-up cases · 1 per passing check | 8 |
| Two independent new edge-case tests · 1 each | 2 |
| Explain one root cause and the test that catches it | 1 |
| Identify one assistant suggestion and how you verified it | 1 |
| Total | 30 |

Record your timed result before fixing anything else. If you ran out of time, try one missed ticket again without a timer. Separate time lost navigating from time lost debugging or testing.

## Compare your changes

Open WALKTHROUGH.md for the reasoning, changes.diff for the two-file patch, or reference/ for a complete runnable solution. Your implementation may differ. Compare behavior and maintainability before comparing lines.
