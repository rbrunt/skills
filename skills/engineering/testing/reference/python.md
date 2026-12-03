# Python

## Tools

| Need | Tool |
|---|---|
| Runner | pytest |
| Properties | hypothesis |
| Snapshots | syrupy |
| HTTP at the edge | `respx` (httpx), `responses` (requests) |
| Clock | `time-machine` or `freezegun` |
| Database in a container | testcontainers |
| Coverage | `pytest-cov` with branch coverage, `diff-cover` for changed lines |
| Mutation | mutmut |
| Lint | ruff with the test preset |
| Smells | `<skill-dir>/scripts/testsmells` |

Use the repo's own runner and dependency setup (`uv run`, `poetry run`, a venv) for every command. `<skill-dir>` is the folder that holds `SKILL.md`.

## Presets

- [templates/ruff-tests.toml](../templates/ruff-tests.toml): ruff rules that catch test smells. Merge into `pyproject.toml` or `ruff.toml`.
- [templates/pytest.toml](../templates/pytest.toml): strict markers, strict xfail, branch coverage. Merge into `pyproject.toml`.

Offer each preset to the user before changing their config.

## Commands

```sh
<skill-dir>/scripts/testsmells tests/                        # smell candidates; --help for options
pytest --cov --cov-branch --cov-report=xml --cov-report=term-missing
diff-cover coverage.xml --compare-branch=origin/main         # changed lines left uncovered
ruff check --select C901 --output-format concise .          # branch-heavy functions
```

`testsmells` needs to know which top-level packages are the project's own to flag patches of them (`T006`). It guesses from `src/` and the repo root; pass `--internal PKG` when it guesses wrong.

**Mutation**: mutmut's CLI and config changed between major versions; run `mutmut --help` and read its config section before use. Limit it to the files under review (its `paths_to_mutate` setting) rather than the whole codebase, and read survivors with `mutmut results` and `mutmut show`.

## Conventions

- Fixtures for expensive setup; factory functions with keyword overrides for test data.
- `tmp_path` for files, `monkeypatch` for environment variables.
- `pytest.raises(SpecificError, match=...)`.
- Fakes as small classes satisfying the same `Protocol` as the real dependency, kept beside the tests that use them or in a shared `tests/fakes.py`.
