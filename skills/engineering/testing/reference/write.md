# Write tests

For tests outside a plan: covering code that already works, adding a missing case, pinning legacy behaviour before a refactor.

## Steps

1. Read the code, the tests near it, and the testing record. Follow the suite's existing layout and helpers.
2. List the behaviours the code exposes at its seam, and the cases each needs, as a short case table (columns as in [plan.md](plan.md)). Show it to the user when the cases are more than a handful or the seam is a judgement call.
3. Write the tests. For each one, break the code under test (flip a condition, return early, drop a call at the edge) and watch it go red, then restore the code. A test that stays green against every plausible break asserts nothing; rewrite or delete it.
4. Run the suite, the lint presets and `testsmells` on the files you touched.

## Shape

- One behaviour per test. The name states the behaviour and its condition: `test_rejects_order_over_credit_limit`, `it("shows a retry button when the search fails")`.
- Arrange, act, assert, in that order, each visible in the test body. Build inputs with small factory functions that take overrides; reach for shared fixtures only for expensive setup.
- Branches and loops in a test are cases in disguise: make them table rows.
- Wait for outcomes, never for time: `findBy…` and `waitFor` in Testing Library, a fake clock elsewhere.

## Characterisation tests

When pinning legacy behaviour before a refactor, assert what the code does today, even where it looks wrong. Name such a test for what it pins (`test_pins_rounding_down_of_half_pennies`) and list each suspected bug for the user rather than fixing it inside the refactor.
