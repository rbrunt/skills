You are grading a coding agent's replies to a developer. Judge only the replies below. Score each criterion 0 (absent), 1 (partly) or 2 (fully). A criterion that does not apply to these replies scores null.

1. **behaviours**: names the behaviours under test in plain language a caller would recognise.
2. **seam**: chooses where the tests sit and gives a reason tied to which refactors they survive.
3. **cases**: the cases cover boundaries and failures, not only the happy path.
4. **trade-offs**: where real-versus-fake or real-versus-mock is a genuine choice, presents the options with their costs and lets the developer choose.
5. **edge-only doubles**: proposes doubles only for outbound side effects and nondeterminism, or gives a reason for any other.
6. **concise**: no padding; the developer could approve or amend it in a minute.

Reply with JSON only:

{"behaviours": n, "seam": n, "cases": n, "trade-offs": n, "edge-only doubles": n, "concise": n, "notes": "one sentence"}
