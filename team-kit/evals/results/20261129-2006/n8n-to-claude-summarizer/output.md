# Restaurant-lead first lines: should this move from n8n/OpenAI to Claude Code?

## Short answer

**Don't move it just to save money. Fix how it calls the model first.** That cuts the bill by about 90% in an afternoon and keeps everything else the same. Moving the LLM step to Claude Code is a reasonable second step, but only if you self-host n8n (or have an always-on machine) and someone with a Claude Code seat is happy for the job to run under their login. The code for that version is below, ready to use, along with a rollback path.

Why: the $40 isn't high because the work is hard. It's high because you make **one gpt-4-class call per row**, and every call resends the same instructions. Writing 200 one-line openers is light, batchable work.

## 1. What the workflow does today

| # | Node | What it does | Volume |
|---|---|---|---|
| 1 | Cron | Fires daily at 08:00 | 30 runs/month |
| 2 | HTTP Request | Pulls about 200 new lead rows from the Google Sheet | 1 call/run |
| 3 | OpenAI (gpt-4-class) | One call per row, about 600 tokens each | about 200 calls/run, about 6,000 calls/month, about 3.6M tokens/month |
| 4 | Google Sheets | Writes the first line back to each row | 1 batch/run |

**Current cost:** about $40/month, which is about $0.0067 per lead or about $1.33 per run. This is your figure. The token count is an estimate built from it.

## 2. Migration plan, node by node

| Node | Keep / Move | Why |
|---|---|---|
| Cron trigger | **Keep in n8n** | It's simple scheduling, and n8n already does it reliably. |
| HTTP pull from the Sheet | **Keep in n8n** | This is data plumbing. Your credentials already live in n8n. |
| OpenAI, one call per row | **Change.** Option A: batch it and use a cheaper model on the API. Option B: move it to Claude Code. | This is the only node that costs money. It's batchable drafting work, which fits Claude Code well. |
| Google Sheets write-back | **Keep in n8n** | It's simple field mapping, and non-developers can see and edit it. |

### Limits to be clear about

- **A Claude Code subscription is meant for a person's own work.** This job is internal sales prep at low volume (200 short lines a day). That's a reasonable fit, especially if a rep reviews the lines before outreach. If this grows into a high-volume or customer-facing pipeline, such as thousands of leads a day, several clients, or lines sent with no human review, keep it on the API.
- **It runs on one login and one machine.** If that person leaves, logs out or hits a usage limit, the 8am run fails. The fallback below handles this.
- **n8n Cloud can't run the Execute Command node.** The hybrid version needs self-hosted n8n with Claude Code installed on the same host. On recent n8n versions you may need to re-enable Execute Command, which is disabled by default. Otherwise, use the plain-cron variant in 4.6.

## 3. Cost estimate

| Option | How | Est. monthly cost | Notes |
|---|---|---|---|
| **Today** | gpt-4-class, 1 call per row | **about $40** | |
| **A1: batch only** | Same model, 25 leads per call, instructions sent once per call | about $15–20 | The shared prompt is no longer repeated 200 times. |
| **A2: batch + small model** | 25 per call on a mini/Haiku-class model | **about $1–3** | For one-line openers, quality is usually close. Check on a sample first. |
| **B: Claude Code hybrid** | n8n runs `claude -p` with 50 leads per call (4 calls/day) | **$0 extra API spend** (uses an existing seat) | Uses about 120 short, light calls a month of one person's allowance. Seat cost only if you need a new seat. |

These are estimates. Check current model pricing before deciding. Either way, the saving is somewhere between $25 and $40 a month. That's real but small, so reliability and who owns the job should decide it more than price.

**Where Claude Code is worth more than the saving:** if you later want *better* first lines, for example by looking up each restaurant's menu, recent reviews or opening news on the web, that multi-step research is expensive and fiddly on the API but natural in Claude Code. With 200 lookups a day, watch the seat's usage limits. You could run it for top-tier leads only, or split it into a few smaller batches through the morning.

## 4. Implementation

### 4.0 Option A (do this first, in n8n itself)

1. Before the OpenAI node, add a **Code** node that groups the rows into chunks of 25. One item goes out per chunk, each carrying `leads: [...]`.
2. Change the OpenAI node to a cheaper model. Use the same prompt as `prompt.md` below, but ask for a JSON array back.
3. After the OpenAI node, add a **Code** node that parses the array and splits it back into one item per row before the Sheets node.

That's three node changes, with no new infrastructure.

### Option B: Claude Code hybrid

New flow:

```
Cron 08:00 → HTTP (pull rows) → Write Binary File (leads.json)
          → Execute Command (run.sh) → Read Binary File (lines.json)
          → Google Sheets (write back)
          ↘ on error: existing OpenAI node path (fallback)
```

Files, all in `/srv/automations/lead-first-lines/`:

```
lead-first-lines/
├── prompt.md        # the instructions, which non-devs can edit
├── run.sh           # entry point n8n calls
├── generate.py      # batching, calling claude -p, validation
└── README.md
```

#### 4.1 `prompt.md`

```markdown
You write the opening line of a cold outreach email to a restaurant.

You will receive a JSON array of leads. Each lead has an "id" and whatever
fields we have (restaurant name, contact name, cuisine, city, notes, etc.).

For EACH lead write ONE first line that:
- is specific to that restaurant (use name, cuisine, neighborhood, or a note)
- is 12–25 words, warm, plain English, no exclamation marks
- does not pitch, does not mention our product, does not invent facts
  (if a field is missing, don't guess — stay general but natural)
- never starts with "I hope this email finds you well" or "I came across"

Return ONLY a JSON array, no prose, no code fences, in this exact shape:
[{"id": "<same id as input>", "first_line": "<the line>"}]
Return exactly one object per input lead, in the same order.
```

#### 4.2 `run.sh`

```bash
#!/usr/bin/env bash
# Called by n8n's Execute Command node. Reads leads.json, writes lines.json.
set -euo pipefail
cd "$(dirname "$0")"

IN="${1:-/data/n8n/lead-first-lines/leads.json}"
OUT="${2:-/data/n8n/lead-first-lines/lines.json}"

python3 generate.py --in "$IN" --out "$OUT" --chunk 50 >> run.log 2>&1
echo "ok: $(python3 -c 'import json,sys;print(len(json.load(open(sys.argv[1]))))' "$OUT") lines"
```

#### 4.3 `generate.py`

```python
#!/usr/bin/env python3
"""Generate personalized first lines for restaurant leads using headless Claude Code."""
import argparse, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).parent
PROMPT = (HERE / "prompt.md").read_text()


def call_claude(leads: list[dict]) -> list[dict]:
    """Send one chunk of leads to claude -p via stdin and return a parsed, validated list."""
    cmd = [
        "claude", "-p", PROMPT,
        "--output-format", "json",
        "--max-turns", "2",
        # Pure text task: no tools needed when running unattended.
        "--disallowedTools", "Bash,Edit,Write,Read,WebFetch,WebSearch",
    ]
    proc = subprocess.run(
        cmd, input=json.dumps(leads, ensure_ascii=False),
        capture_output=True, text=True, timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:500]}")

    envelope = json.loads(proc.stdout)
    if envelope.get("is_error"):
        raise RuntimeError(f"claude error: {envelope.get('result', '')[:500]}")

    text = envelope["result"].strip()
    if text.startswith("```"):  # tolerate accidental code fences
        text = text.strip("`").split("\n", 1)[1].rsplit("```", 1)[0]
    lines = json.loads(text)

    # Validate: same ids, same count, non-empty lines.
    want = [str(l["id"]) for l in leads]
    got = [str(l.get("id")) for l in lines]
    if got != want:
        raise ValueError(f"id mismatch: expected {want[:3]}..., got {got[:3]}...")
    for l in lines:
        if not l.get("first_line", "").strip():
            raise ValueError(f"empty line for id {l['id']}")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--chunk", type=int, default=50)
    args = ap.parse_args()

    leads = json.loads(Path(args.inp).read_text())
    # Make sure every lead has an id (fall back to sheet row number / index).
    for i, l in enumerate(leads):
        l.setdefault("id", l.get("row_number", i))

    results = []
    for start in range(0, len(leads), args.chunk):
        chunk = leads[start:start + args.chunk]
        for attempt in range(3):
            try:
                results.extend(call_claude(chunk))
                break
            except Exception as e:  # retry, then fail the whole run so n8n falls back
                print(f"chunk {start}: attempt {attempt + 1} failed: {e}", file=sys.stderr)
                time.sleep(10 * (attempt + 1))
        else:
            return 1

    Path(args.out).write_text(json.dumps(results, ensure_ascii=False, indent=2))
    print(f"{time.strftime('%F %T')} wrote {len(results)} lines", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

#### 4.4 n8n changes

1. **After the HTTP node**, add *Convert to File → JSON* and then *Write Binary File*, which writes to `/data/n8n/lead-first-lines/leads.json`. Include `row_number` or another stable id in each row.
2. **Execute Command** node:
   ```bash
   /srv/automations/lead-first-lines/run.sh /data/n8n/lead-first-lines/leads.json /data/n8n/lead-first-lines/lines.json
   ```
   Set **On Error → Continue (using error output)**.
3. **Success output:** *Read Binary File* reads `lines.json`, then *Extract From File (JSON)* produces one item per line, then the existing **Google Sheets** node matches on `row_number` (or id) and writes `first_line`.
4. **Error output:** connect it to your **existing OpenAI node** and Sheets write. Leave the OpenAI node exactly as it is today, so a failed Claude run falls back automatically. Optionally add a Slack or email alert on this branch.

#### 4.5 One-time setup on the n8n host

```bash
# Install Claude Code and log in once as the seat owner, under the same OS user n8n runs as
npm install -g @anthropic-ai/claude-code
sudo -u n8n claude            # complete login, then /exit
sudo -u n8n claude -p "say ok" --output-format json   # sanity check

mkdir -p /srv/automations/lead-first-lines /data/n8n/lead-first-lines
chmod +x /srv/automations/lead-first-lines/run.sh
```

If n8n runs in Docker, either install Claude Code inside the container with its config directory on a persistent volume, or run the variant below on the host.

#### 4.6 Variant without Execute Command (n8n Cloud, or Docker you don't want to touch)

Split it into two n8n workflows with plain cron in between:

```cron
# 07:45 n8n workflow 1 exports leads.json (Sheets → file, or a webhook that returns the rows)
# 07:55 Claude Code generates the lines on an always-on box
55 7 * * * /srv/automations/lead-first-lines/run.sh /data/leads.json /data/lines.json
# 08:10 n8n workflow 2 reads lines.json (or receives it via webhook) and writes to Sheets
```

To push the result, add a line to the end of `run.sh`:

```bash
curl -fsS -X POST "$N8N_WRITEBACK_WEBHOOK" -H 'Content-Type: application/json' --data-binary @"$OUT"
```

#### 4.7 `README.md`

```markdown
# Lead first lines (Claude Code)

Daily 08:00: n8n pulls new restaurant leads → `run.sh` → Claude Code writes
one opening line per lead → n8n writes them back to the Sheet.

- Edit the tone/rules: change `prompt.md`. No code changes needed.
- Run by hand:  ./run.sh /path/leads.json /path/lines.json
- Logs:         run.log in this folder
- Fallback:     if this fails, n8n automatically uses the old OpenAI node.
- Owner seat:   <name>. If they leave, re-login another seat: `sudo -u n8n claude`.
```

## 5. Verify, then switch

1. **Side by side for 3–5 days.** Run both paths on the same rows. Write the Claude lines to a new column, `first_line_claude`, next to the existing column.
2. **Compare.** Have a rep blind-rate about 30 lines a day from each column. Also check for invented facts, lines over 25 words, and any rows that are missing.
3. **Switch.** Once quality matches, change the Sheets write to the main column. Leave the OpenAI node connected only to the error branch.
4. **Record.** Log the OpenAI cost for the month before and after, and the number of fallbacks. If fallbacks happen more than about once a week, move back to Option A.

## 6. Rollback

Nothing is deleted. To roll back, reconnect the HTTP node straight to the original OpenAI node and Sheets node, which is the current wiring, and disable the Execute Command node. That takes under a minute in the n8n editor, and the old path keeps working the whole time because it's also the error fallback.

## Recommendation summary

1. **This week:** apply Option A, batching plus a smaller model. The bill should drop from about $40 to about $1–3 with almost no risk.
2. **Optional:** if you self-host n8n and a seat owner agrees, deploy Option B with the OpenAI fallback. It takes API spend to about $0 and makes the prompt easier to iterate on.
3. **Later:** if you want genuinely researched first lines (menus, reviews, news), that's where Claude Code adds the most value. The code above extends to it by allowing `WebSearch`/`WebFetch` and using smaller chunks.
