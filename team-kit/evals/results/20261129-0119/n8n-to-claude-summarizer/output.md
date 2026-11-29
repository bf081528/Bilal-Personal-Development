# Restaurant-lead first lines: should we move it?

## Short answer

**Yes, change it, but you don't need to leave n8n to save most of the money.** The $40/month comes from two avoidable choices, not from where the workflow runs:

1. **One call per row.** About 6,000 calls a month, each one re-sending the same instructions. Most of the ~600 tokens per call is that repeated prompt, not the lead.
2. **An expensive gpt-4-class model for a one-sentence task.** Writing a 20-word opener from 5–6 spreadsheet fields doesn't need a frontier model.

Send 25 leads per call and use a small model, and the job drops from about **$40 to about $1 a month**. Keep n8n for the trigger and the Sheets plumbing.

Moving the LLM step to **Claude Code headless** (on a seat you already pay for) brings the marginal cost to $0, but it adds a dependency on someone's machine and login. At $1/month on the API, that trade isn't worth it for a daily production job. The Claude Code version is included below anyway, in case you want it.

**Recommendation: Option B** (n8n with a batched call to Claude Haiku 5.5 on the API). Run a quality check on 50 rows first. If the lines read flat, step up to Sonnet 5.5, which is still about 70–85% cheaper than today.

---

## 1. What the workflow does today

| # | Node | What it does | Volume |
|---|---|---|---|
| 1 | Cron | Fires daily at 08:00 | 30 runs/month |
| 2 | HTTP Request | Pulls ~200 new rows from the leads Sheet | 30 calls/month |
| 3 | OpenAI (gpt-4-class) | One call per row, ~600 tokens each, writes a first line | **~6,000 calls, ~3.6M tokens/month** |
| 4 | Google Sheets | Writes the lines back to the rows | 30 runs/month |

**Cost check (an estimate; confirm it against your OpenAI invoice):** 3.6M tokens for $40 is about $11 per million tokens blended. That matches older GPT-4-Turbo-style pricing (about $10 in / $30 out per M). If you're on a newer gpt-4o-class model, your real token count is higher than 600 per call, probably because of long instructions or examples in the prompt. Either way, batching and a smaller model help.

## 2. Migration plan

| Node | Keep / Move | Why |
|---|---|---|
| Cron 08:00 | **Keep in n8n** | Reliable trigger with retries, and non-developers can see it |
| HTTP pull from Sheet | **Keep in n8n** | Simple data plumbing, n8n is good at this |
| OpenAI per-row node | **Replace** with one batched step: an Anthropic node / HTTP node (Option B) or Execute Command running a script (B or C) | This is where all the cost is. Batch 25 rows per call and use a cheaper model |
| Google Sheets write-back | **Keep in n8n** | Map `row_id` → `first_line` back to the row |
| *(new)* `low_info` flag column | **Add** | The model flags rows with too little detail to personalize, so a human can check those |

## 3. The options and what each costs

Assumptions: 6,000 leads/month. Per-row today: ~500 input and ~100 output tokens. With 25 rows per call, the instructions are sent 240 times a month instead of 6,000, so input drops to roughly 1.5M tokens/month. Output stays around 0.5M (about 40 tokens per line plus JSON).

| Option | Where the LLM runs | Est. $/month | Effort | Notes |
|---|---|---|---|---|
| **A. Today** | OpenAI gpt-4-class, per row | **~$40** | none | |
| A′. Quick fix, stay on OpenAI | Swap to a mini model in the same node, optionally batch | ~$1–3 | 15 min | Smallest change. Check quality |
| **B. Recommended** | Claude Haiku 5.5 ($0.10 in / $0.50 out per M), batched ×25 | **~$0.40** | 1–2 h | Use `claude-sonnet-5-5` ($2 / $10) if quality needs it: **~$8**, or **~$4** via the Batch API (50% off, results within 24h, so trigger it earlier) |
| C. Claude Code headless | `claude -p` on a team member's seat, via Execute Command | **$0 marginal** | 2–3 h | Needs an always-on machine with a logged-in seat. Uses that person's usage limits (light: 8 calls/day). See caveats |

### Honest caveats on Option C (Claude Code subscription)
- A Claude Code subscription is meant for a person's own work. A daily, unattended job that writes your company's outbound sales copy is closer to production automation, and that belongs on the API. It's fine as a small job a named person owns and reviews. It's the wrong home if this grows to thousands of leads a day or becomes customer-facing.
- It only runs if the host machine is on at 8am and the CLI login hasn't expired. n8n Cloud can't run `claude` itself, so you'd need self-hosted n8n or a separate machine with cron.
- The saving over B is about **$0.40/month**. The business case for C is only "we already have the seat and want zero API keys". It isn't a cost case.

## 4. Implementation

Files are in `lead-firstlines/`:

| File | Purpose |
|---|---|
| `lead-firstlines/prompt.md` | The instructions. Kept separate so sales or marketing can edit them without touching code |
| `lead-firstlines/firstlines_api.py` | Option B: Claude API, Haiku 5.5, 25 rows per call, structured JSON output, checks that every row came back |
| `lead-firstlines/run_claude_code.sh` | Option C: the same job via `claude -p` headless, 25 rows per call, 3 retries per chunk |

> ⚠️ I couldn't execute or syntax-check these scripts in this environment, so they have not been run. Do a dry run on a copy of the sheet first (step 5).

### The prompt (`lead-firstlines/prompt.md`)
```
You write the opening line of a cold email to a restaurant.
You will receive a JSON array of leads. Each lead has a `row_id` plus whatever columns the sheet holds ...
For EACH lead, write ONE first line that:
- is 12-25 words, plain and conversational, no exclamation marks
- mentions something specific to that restaurant ... Never invent facts that aren't in the row.
- does not pitch, does not mention our product, and does not start with "I"
- if the row has too little detail to personalize ... set "low_info": true
Return ONLY a JSON array ... [{"row_id": "<row_id>", "first_line": "<text>", "low_info": false}]
```
Paste your current OpenAI prompt's tone and style rules into this file so the voice stays the same.

### Option B: core of `firstlines_api.py`
```python
MODEL = "claude-haiku-5-5"   # or "claude-sonnet-5-5"
CHUNK = 25
response = client.messages.create(
    model=MODEL,
    max_tokens=4000,
    system=PROMPT,
    output_config={"effort": "low",
                   "format": {"type": "json_schema", "schema": SCHEMA}},  # guaranteed-valid JSON
    messages=[{"role": "user", "content": json.dumps(rows)}],
)
# then: check stop_reason, parse, and confirm every row_id came back
```
Run it with `python firstlines_api.py leads.json > lines.json`, with `ANTHROPIC_API_KEY` set and `pip install anthropic`.

**No-code alternative for B:** in n8n, put an **Aggregate** node after the HTTP pull (or a Code node that groups items into chunks of 25), then an **Anthropic chat model node** or an **HTTP Request** to `https://api.anthropic.com/v1/messages` with the contents of `prompt.md` as the system prompt and the chunk as JSON. Then a Code node does `JSON.parse` and **Split Out**, and the existing Sheets node writes the results. This keeps everything visual for non-developers.

### Option C: the `claude -p` command
```bash
claude -p "$(cat prompt.md)" \
  --output-format json \
  --max-turns 1 \
  --allowedTools "" \
  < chunk.json            # 25 leads in on stdin; the answer is in the JSON's .result
```
`run_claude_code.sh` loops this over 25-row chunks, retries failed chunks, checks that the row counts match, and prints one merged JSON array.

### Wiring it into n8n (Options B-script and C)
```
Cron 08:00
  → HTTP Request (pull new rows, as today)
  → Code: add row_id (sheet row number) and keep only the fields the prompt needs
  → Convert to File (JSON) → Read/Write Files from Disk: /data/leads.json
  → Execute Command: /srv/lead-firstlines/run_claude_code.sh /data/leads.json
                      (or: python /srv/lead-firstlines/firstlines_api.py /data/leads.json)
  → Code: return JSON.parse($json.stdout).map(x => ({json: x}))
  → Google Sheets: update row by row_id → first_line, low_info
  → (on error) Slack/email alert: "first lines failed, n8n rerun needed"
```
Execute Command needs self-hosted n8n. Without n8n, use a plain cron on the same box: `0 8 * * * cd /srv/lead-firstlines && ./run_daily.sh >> log.txt 2>&1`, where `run_daily.sh` does the Sheet read and write with the Sheets API or `gspread`.

## 5. Verify and switch over

1. **Shadow run, 3–5 days:** keep the OpenAI node live. Add the new branch writing to a `first_line_v2` column on the same rows.
2. **Compare:** have someone on sales blind-rate about 50 pairs (old vs new) for specificity, accuracy (no invented facts) and tone. Also check that the `low_info` rate looks sensible.
3. **Decide the model:** if Haiku 5.5 is at least as good, keep it. If not, switch `MODEL` to `claude-sonnet-5-5` and re-check 20 rows.
4. **Switch:** disable (don't delete) the OpenAI node, point the Sheets write at `first_line`, and set a spend alert on the API key (e.g. $10/month).
5. **Record:** before = the OpenAI invoice line (about $40). After = the first month's Anthropic usage, which should be about $0.40 on Haiku and about $8 on Sonnet.

## 6. Rollback

Nothing is deleted. The old OpenAI node stays in the workflow, disabled. To roll back, re-enable it and disable the new branch, which takes 2 minutes in the n8n editor. The prompt file and scripts are versioned in the `lead-firstlines/` folder, so a bad prompt edit can be reverted on its own.

## 7. When to revisit
- **More than ~2,000 leads/day**, or the lines start going straight to customers with no review: keep it on the API (B). Don't run it on a subscription seat.
- **Prompt grows** (examples, brand guide over ~1–2K tokens): batching already spreads that cost across rows. Add prompt caching if it gets large.
- **Need research per lead** (look up the restaurant's site or reviews before writing): that's where Claude Code (C) or the API's web search tool starts to earn its place, because it's multi-step reasoning rather than a one-line rewrite.
