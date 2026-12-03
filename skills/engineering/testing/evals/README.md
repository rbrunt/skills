# Evals for the testing skill

Does the skill change what the agent does, and does it earn its context? Each scenario runs with the skill and without it, and is graded by deterministic checks on the transcript and the repo afterwards, with an optional LLM-judge rubric for the parts checks cannot see.

```sh
skills/engineering/testing/evals/run --help
skills/engineering/testing/evals/run -n 3 -j 6            # everything, 3 runs each, 6 at a time
```

- `scenarios.toml`: the scenarios, their turns and checks.
- `repos/`: the fixture repos each run starts from.
- `rubric.md`: the judge's rubric, used with `--judge`.
- `results/`: per-run transcripts and a `summary.json` (git-ignored).

Runs spend real tokens and take minutes each. They run `claude -p` in a temporary copy of the fixture repo, accepting edits and allowing test, git and package-manager commands there.

Runs load project settings only, but your user-level `CLAUDE.md` still applies to both conditions. A baseline run that invokes a `testing` skill (say, from a user-level install) is marked contaminated in the summary.

Outcomes vary between runs; compare conditions over at least 3 runs each.
