# Locking approved tests

An optional Claude Code hook that refuses edits to approved tests. It guards against an agent bending a test to pass; it is not a sandbox, since a shell command can still change the file.

## Install (the user does this)

1. Copy `<skill-dir>/scripts/lock-tests-hook` into the repo, e.g. `.claude/hooks/lock-tests-hook`, and make it executable.
2. Add to `.claude/settings.json`:

   ```json
   {
     "hooks": {
       "PreToolUse": [
         {
           "matcher": "Edit|Write|MultiEdit|NotebookEdit",
           "hooks": [{ "type": "command", "command": ".claude/hooks/lock-tests-hook" }]
         }
       ]
     }
   }
   ```

3. Create `.claude/locked-tests`: one glob per line, relative to the repo root; `#` starts a comment.

## Use

- After the outer tests are red and committed, add their paths to `.claude/locked-tests`.
- When a locked test needs to change, the user removes its line, or agrees to you removing it.
- When the feature is done, the lines can stay: the tests remain the spec.

The hook blocks a matching edit and tells the agent to stop and ask. Run `lock-tests-hook --help` for its behaviour.
