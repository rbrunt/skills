# Plan tests before implementing

Agree what the change must do, as executable cases, before any production code. The plan is the conversation; the approved tests are its record.

## 1. Read

1. The code the change touches, its callers, and the tests already near it.
2. The testing record and the test commands (`package.json` scripts, `pyproject.toml`, `Makefile`, CI config).
3. For a bug fix: reproduce the bug, and note the seam where it is observed.

Send wide reading to small-model subagents and ask for `path:line` evidence.

## 2. Draft the plan

Present these sections, short and in the user's words:

- **Behaviours**: one sentence each, as a caller would describe them.
- **Seam**: where the tests sit, why, and which refactors they survive. When two seams are reasonable, give both with their costs.
- **Case table**:

  | # | Case | Given / input | Expected | Seam | Form |
  |---|---|---|---|---|---|

  *Form* is example, table row, property or snapshot (see [data.md](data.md)). Cover the happy path, boundaries (empty, one, limit, limit + 1), invalid input, and failures at the edge (timeout, error response, duplicate delivery). For a bug fix, case 1 reproduces the bug.
- **Doubles**: each dependency the tests cross, marked real, fake or mock. Where the choice is a trade-off, list the options with speed, fidelity and setup cost, and recommend one (see [doubles.md](doubles.md)).
- **Approved set**: the test files that become the locked outer tests.
- **Out of scope**: what goes untested, and why.

**Gate:** stop and wait. The plan is approved when the user has accepted the case table, the seam and the doubles. Fold each change they ask for into the plan and show the changed rows.

## 3. Write the outer tests, red

1. Write every approved case at the outer seam, in one batch.
2. Run them. Each new test is red for the reason its row expects: an assertion about missing or wrong behaviour. An import error, syntax error or missing fixture is a broken harness, not red: add the minimal signature or stub so the test reaches its assertion, then run again.
3. Show the user the failing summary.
4. Commit the tests on their own, so later changes to them stand out in review. If the repo uses the locking hook, add their paths to `.claude/locked-tests` (see [locking.md](locking.md)).

**Gate:** every approved case exists and is red for its expected reason.

## 4. Implement

1. Make the outer tests pass. Drive inner logic with inner tests one at a time: write one, see it red, make it green, tidy.
2. When an approved test looks wrong, stop and tell the user why. Change it only with their agreement.

## 5. Finish

1. Run the whole suite, the lint presets, and `testsmells` on the test files you touched.
2. Run diff coverage on the changed lines (see the stack reference). Report changed branches left uncovered, with a reason or a proposed case for each.
3. Add any decision the user made about seams, doubles or commands to the testing record.

**Done when:** the suite is green, the approved tests are unchanged or changed with agreement, and every uncovered changed branch is reported.
