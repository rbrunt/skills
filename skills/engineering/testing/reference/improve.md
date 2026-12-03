# Improve a suite

Find what the suite fails to catch or catches for the wrong reasons, then fix it in small, approved steps. Progress is measured against the suite's own earlier state, never against a fixed percentage.

## 1. Survey

Run these in parallel, each in a small-model subagent that returns raw findings with `path:line`:

1. **Smells**: `testsmells` over the Python tests; ESLint with the test preset over the TypeScript tests. If the preset isn't installed, run the plugins ad hoc or offer to install it.
2. **Coverage**: branch coverage for the whole suite, listing the files with the most uncovered branches.
3. **Complexity**: the most branch-heavy functions (ruff `C901`, ESLint `complexity`), joined with their coverage.
4. **Mutation**: the mutation tool on a sample, the five or so most complex or most critical files rather than the whole codebase.

Commands are in the stack references. If the repo keeps a baseline from an earlier run (see step 6), load it.

## 2. Verify

Treat every finding as a lead. Open the test and the code it covers, and decide whether it is a real smell (see [smells.md](smells.md)). An absence assertion guarding a leaked secret, or a log assertion on an audit trail, is the test doing its job. This step is judgement: keep it on the strongest model.

## 3. Report

Group findings by smell, worst first. For each group: the count, two or three `path:line` examples, why it matters here, and the fix. Rank by the risk of the code under test: a tautology over payment logic outranks one over string formatting.

Then:

- **Coverage**: the complex functions with weak coverage, each with the missing behaviour in a phrase.
- **Mutation**: the surviving mutants, each read as a behaviour no test pins ("changing `>=` to `>` in `credit_limit_exceeded` goes unnoticed").
- **Trend**: if a baseline exists, the change since it.

## 4. Plan

Propose fix batches, each small enough for one commit: one smell class in one area, or one module's coverage gaps. Order: worst smell on the riskiest code first. For each batch, state what changes and how you will show it worked (the smell count drops, named mutants die, the suite stays green).

**Gate:** stop and wait for the user to approve, reorder or cut batches.

## 5. Fix

One batch at a time, one commit each.

- Deleting a test: the commit says which plausible bug it could never catch.
- Replacing mocks with real collaborators or fakes: run the mutation tool on that module before and after, so coverage of behaviour is shown not to fall.
- A test that fails after a fix has found a bug or a wrong assumption. Report it; keep the assertion strength.

## 6. Close

Report the before-and-after numbers for each batch. Offer to save them as a baseline file the next `improve` run compares against; the file is the user's choice, off by default.

**Done when:** every approved batch is committed or explicitly dropped, and the report shows its effect.

## Delegation

| Work | Model |
|---|---|
| Running checks, coverage and mutation tools; collecting and grouping raw output; finding test conventions and docs | Small, fast |
| Verifying findings; ranking risk; writing replacement tests; deciding a test is dead | Strongest |

Give each subagent the exact command, the paths, and the output shape you want. Name the model tier, not a model id, in anything you record.
