#!/usr/bin/env python3
# Blocks Claude Code from reading secrets or running destructive commands.
import json, re, sys
call = json.load(sys.stdin)
text = json.dumps(call.get("tool_input", {}))
if re.search(r"\.env\b|credentials|id_rsa", text) or re.search(r"rm\s+-rf\s+(/|~|\.\s|\*)", text):
    print("Blocked by team safety hook: secrets and destructive deletes are off-limits.", file=sys.stderr)
    sys.exit(2)   # exit code 2 = block the tool call and tell Claude why
sys.exit(0)
