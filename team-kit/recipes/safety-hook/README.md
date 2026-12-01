# Team safety hook

Blocks Claude Code from reading secret files (`.env`, credentials, SSH keys) and from destructive deletes
(`rm -rf /`, `~`, `.`, `*`) on every machine that has it. **Tested** 2026-12-01: a headless run asked to show
`.env` was blocked with the hook's message, an ordinary file read went through, and Claude declined to
work around the block.

## Install (per project or team repo)
```bash
mkdir -p .claude/hooks && cp guard.py .claude/hooks/guard.py
cp settings.example.json .claude/settings.json   # or merge its "hooks" block into your existing settings
```
How it works: before every Bash/Read/Edit/Write call, Claude Code sends the call as JSON to `guard.py`.
Exit code 2 blocks the call and shows the message to Claude; exit code 0 lets it run.
Edit the two regular expressions to match your own secret file names.
