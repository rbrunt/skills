---
name: testing
description: "Testing practice for Python and TypeScript (backend and React): agree a test plan before implementing a feature, bug fix or behaviour change; write tests; improve an existing suite's smells, coverage and mutation score."
argument-hint: "[plan · write · improve] [feature, files or suite]"
---

Tests pin **behaviour** at a **seam**: a boundary where a caller observes what the code does. A good test survives every refactor that keeps behaviour and goes **red** when behaviour changes.

## Setup

1. Pick the mode:

   | Mode | When | Reference |
   |---|---|---|
   | `plan` | Before production code for a feature, bug fix or behaviour change | [reference/plan.md](reference/plan.md) |
   | `write` | Adding or changing tests outside a plan, e.g. for code that already works | [reference/write.md](reference/write.md) |
   | `improve` | Find an existing suite's smells and fix them in small steps | [reference/improve.md](reference/improve.md) |

   Starting an implementation means `plan` first. A trivial change (rename, typo, config value, dependency bump) skips it: say `Skipping the test plan: <reason>` in one line and carry on.
2. Read the mode's reference, and the stack reference for the files you will touch: [reference/python.md](reference/python.md) or [reference/typescript.md](reference/typescript.md).
3. Find the repo's **testing record**: the section of its README, CONTRIBUTING, docs or `AGENTS.md`/`CLAUDE.md` that holds test commands and past decisions about seams and doubles. Decisions already recorded there are settled; build on them.

## Principles

- **Seam first.** The default seam is the public behaviour boundary of a module or feature: a service function or API handler with a real or fake store behind it, a React component rendered with Testing Library and driven with user-event, the network answered by MSW. Plain unit tests suit pure logic with many cases. Playwright covers a few critical journeys end to end. The pyramid is the cost check: keep slow tests few, and move a case down to a faster seam when it can be seen there.
- **Assert what a caller sees**: return values, rendered text and roles, state read back through the public API, side effects recorded at the edge. Every test names a plausible bug that turns it red. [reference/smells.md](reference/smells.md) catalogues the tests that fail this.
- **Real or fake inside, doubles at the edge.** The **edge** is outbound side effects (email, payments, third-party HTTP, queues) and nondeterminism (clock, randomness, generated ids). Inside it, use the real thing or a fake. When real versus fake is a trade-off, put the trade-off to the user and let them choose. A mock anywhere else carries a stated reason. See [reference/doubles.md](reference/doubles.md).
- **Tests as data.** Express cases as rows: inline tables first, generated data files when cases are many, small reviewed snapshots for rendered output, properties for invariants. See [reference/data.md](reference/data.md).
- **Approved tests are the spec.** A test from an approved plan changes only with the user's agreement. When one looks wrong, stop and tell the user why.
- **Red before green.** Watch each new test fail, for the reason its case expects, before writing the code that passes it.
- **Record decisions where humans read them.** When the user settles a seam, a real-versus-fake choice or a test command, add it to the testing record with a one-line reason. With no human-facing record in the repo, propose where to start one and ask.
- **Delegate by judgement.** Mechanical work (running checks, collecting coverage and mutation output, finding conventions) goes to subagents on a small, fast model. Judgement (choosing seams, writing case tables and tests, deciding whether a test is meaningful, prioritising fixes) stays on the strongest model. Subagent reports are leads: open the evidence before acting on it.
