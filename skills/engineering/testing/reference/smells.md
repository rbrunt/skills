# Test smells

Each smell is a test that can pass while the code is broken, or that breaks while the code is fine. *Detected by* names the deterministic check where one exists: `T0xx` codes come from `scripts/testsmells` (Python), rule names from the presets in `templates/`. A flag is a candidate; the judgement is yours.

## Tests that cannot fail

**No assertion** (`T001`; `vitest/expect-expect`). The test runs code and checks nothing. Fix: assert the outcome, or delete.

**Tautology** (`T002`; ruff `PLR0124`, `B015`). The expected value comes from the same place as the actual: `assert x == x`; asserting that a mock returns what it was configured to return; computing the expectation with the algorithm under test. Fix: write the expected value literally, or derive it independently (a hand-worked example, an oracle, a property).

**Constant assertion** (`T003`; ruff `B011`, `PT015`; preset rule on `expect(<literal>)`). `assert True`, `expect(true).toBe(true)`. Fix: delete.

**Paranoia** (`T004`). Asserting that something which nothing suggests would happen does not: `assert sum(1, 2) != 5`, `assert "boogieman" not in result`, `assert_not_called()` on a path that never reaches the call. Fix: delete. Keep an absence assertion only when it names a real regression: a secret absent from a log line, a duplicate charge not made.

**Change detector** (`T005`). Asserting logs, metrics or internal call sequences rather than outcomes. These break on every refactor and catch little. Fix: assert the outcome. Keep it when the log or metric *is* the product (an audit trail, a billing event).

## Tests that cannot survive a refactor

**Mocked internals** (`T006`; preset `no-restricted-syntax` on `vi.mock`/`jest.mock` of relative paths). Patching your own modules ties the test to today's call graph. Fix: test at the seam with real collaborators and doubles only at the edge. In React, mocking a custom hook is acceptable when MSW-backed tests cover that hook's network behaviour; record that decision.

**Implementation-detail queries** (`testing-library/no-node-access`, `no-container`). Selecting by class name or DOM structure, reading component state, calling hook internals. Fix: query by role, label and text, as a user finds things.

**Test-only production code**. Methods, flags or exports that only tests call, or a helper kept alive only by its test. Fix: test through the public seam and delete the hook.

## Tests that mislead

**Conditional assertions** (`vitest/no-conditional-expect`, `no-conditional-in-test`; ruff `PT017`). An `if` or `try` in a test lets some paths assert nothing. Fix: one table row per path.

**Broad raises** (ruff `PT011`, `PT012`). `pytest.raises(Exception)` passes on any bug. Fix: the specific exception, with `match=`.

**Focused or skipped tests left in** (`vitest/no-focused-tests`, `no-disabled-tests`; pytest `xfail_strict`). Fix: run them, or delete them with a reason.

**Sleeps and real clocks**. Timing-based waits make tests slow and flaky. Fix: fake clock, `findBy…`, an injected clock.

**Validating guarantees**. Asserting an invariant the construction already guarantees, such as that a list is sorted right after building it with `sorted()`. Fix: encode the guarantee in a type, or delete.

**Snapshot blobs**. A large snapshot nobody reads approves whatever it holds. Fix: snapshot a small projection, or assert the few fields that matter.

## Gaps the suite hides

**Thin coverage of complex code**. Branch-heavy code (ruff `C901`, ESLint `complexity`) with few cases, or changed branches with no test. Coverage finds these; a table or property usually closes them.

**Surviving mutants**. A mutation tool changed the code and every test still passed. Each survivor is a behaviour the suite does not pin. Fix: add the case that kills it, or accept it as equivalent with a reason.
