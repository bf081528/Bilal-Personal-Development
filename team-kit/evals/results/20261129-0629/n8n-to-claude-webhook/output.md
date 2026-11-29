# Should the WhatsApp GPT bot move to Claude Code?

## Short answer

**No, not the real-time replies.** A bot that replies to customers in real time, around 3,000 times a day, is a customer-facing production workload. Claude Code is the wrong tool for it:

- **Terms and limits.** A Claude Code subscription covers one person's own work. It is not meant to power a product your customers talk to, and 3,000 headless runs a day would quickly hit that person's usage limits. When the limit hits, customers get no reply.
- **Latency.** Each `claude -p` call starts a full agent process. That typically takes several seconds per message. A direct API call to a small model is usually about 1–2 s.
- **Reliability.** Everything would run on one machine logged into one person's account, with no SLA.
- **Data.** Customer messages would go through a personal developer setup instead of an org API account.

**What to do instead:**

1. **Keep n8n** for the WhatsApp webhook, routing and sending. It already works well for this.
2. **If you want to move off GPT**, swap the OpenAI call for the **Claude API** using `claude-haiku-5-5`. It's a one-node change in n8n, and the estimate below puts it at about $13–25/month.
3. **Use Claude Code for the part it fits**: a **nightly review** of yesterday's conversations. It finds bad answers, missing FAQ facts and handoff reasons, and proposes edits to the prompt. That's one run per day, read by a person, which fits a subscription seat.

All three options are written out below and in `whatsapp-claude/`, so you can compare them side by side.

---

## 1. Migration plan

You didn't share the n8n export, so this uses the usual shape of a WhatsApp + GPT workflow. Adjust the rows to match your nodes.

| Node | Decision | Why |
|---|---|---|
| WhatsApp webhook trigger (Meta Cloud API / Twilio) | **Keep in n8n** | Real-time event. n8n handles it well |
| Parse message, look up customer / history | **Keep in n8n** | Simple data plumbing |
| OpenAI chat node (GPT) | **Switch to the Claude API** (optional), **not Claude Code** | Real-time, high-volume, customer-facing. Needs the API |
| Send reply via WhatsApp API | **Keep in n8n** | Side effect, already works |
| Store conversation (DB / Sheet) | **Keep in n8n** | Also feeds the nightly review |
| *(new)* Nightly conversation review | **Add as a Claude Code job** | Batch analysis read by a person, once a day. Fits a subscription |
| *(new)* Handoff alert | **Add in n8n** | Triggered when the reply contains `[HANDOFF]` |

---

## 2. Cost estimate (per month)

**Assumptions:** 3,000 replies/day ≈ **90,000/month**. Each reply sends about 2,000 input tokens (roughly 1,500 for the system prompt and FAQ, 500 for history and the new message) and gets about 150 output tokens back. That's about **180M input + 13.5M output tokens a month**. These are estimates. Replace them with your real token counts from the OpenAI usage page or invoice.

| Option | Est. $/month | Notes |
|---|---|---|
| **Today: GPT** (depends on model) | ~$35 if a gpt-4o-mini-class model, ~$585 if a gpt-4o-class model | OpenAI prices from memory; check your invoice |
| **Claude API, Haiku 5.5** ($0.10 in / $0.50 out per 1M) | **~$25 uncached, ~$13 with prompt caching** | Recommended model for this bot. The caching figure assumes cache reads cost about 10% of the input price; confirm on the pricing page |
| Claude API, Sonnet 5.5 ($2 in / $10 out; cache reads $0.10) | ~$495 uncached, ~$240 cached | Only if Haiku's quality falls short in the side-by-side test |
| Claude Code subscription, real-time | **Not a valid option** | $0 extra on paper, but against usage terms and limits, and slow (see above) |
| **Claude Code nightly review** | **$0 extra** on an existing seat | One run a day, ~0.5M tokens. On the API with Sonnet 5.5 it would cost about $25/month instead |

**Bottom line:** if you're on a mini-class GPT model today, moving to Claude saves little money. Choose based on reply quality from the side-by-side test. If you're on a gpt-4o-class model, Haiku 5.5 with caching cuts the bill by more than 90%. Either way, the savings come from the API model you pick, not from Claude Code.

---

## 3. Implementation

### Option A (recommended swap): call the Claude API from n8n

**A1, no new infrastructure.** Replace the OpenAI node with an **HTTP Request** node:

```text
Method:  POST
URL:     https://api.anthropic.com/v1/messages
Headers: x-api-key: {{$credentials.anthropicApiKey}}
         anthropic-version: 2026-10-21
         content-type: application/json
```
```json
{
  "model": "claude-haiku-5-5",
  "max_tokens": 1024,
  "output_config": { "effort": "low" },
  "system": [
    { "type": "text",
      "text": "{{ $('Load prompt').item.json.system_prompt }}",
      "cache_control": { "type": "ephemeral" } }
  ],
  "messages": {{ JSON.stringify($json.history.concat([{ "role": "user", "content": $json.text }])) }}
}
```
Reply text: `{{ $json.content.filter(b => b.type === 'text').map(b => b.text).join('') }}`
If `stop_reason` is `"refusal"`, or the text contains `[HANDOFF]`, send a holding message and alert a person.

Equivalent curl, for testing:
```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "content-type: application/json" \
  -d '{"model":"claude-haiku-5-5","max_tokens":1024,"output_config":{"effort":"low"},
       "system":[{"type":"text","text":"You are the WhatsApp assistant for ACME...","cache_control":{"type":"ephemeral"}}],
       "messages":[{"role":"user","content":"Hi, are you open on Sunday?"}]}'
```

**A2, small reply service** (`whatsapp-claude/realtime/reply.py`). Use this if you want retries, error handling and the prompt file kept in code. n8n's HTTP Request node posts `{history, text}` to it and gets `{reply, handoff, usage}` back.

```python
resp = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    output_config={"effort": "low"},          # chat: low effort = faster, cheaper
    system=[{"type": "text", "text": SYSTEM_PROMPT,
             "cache_control": {"type": "ephemeral"}}],   # same prefix every call -> cached
    messages=messages,                          # last 10 turns + new message
)
if resp.stop_reason == "refusal":               # Haiku has no server-side fallback
    return {"reply": FALLBACK, "handoff": True}
```
```bash
pip install anthropic
ANTHROPIC_API_KEY=sk-ant-... python3 whatsapp-claude/realtime/reply.py   # :8080/reply
```

Caching notes:
- Keep `prompts/system.md` byte-for-byte stable. Don't put timestamps or customer names in it.
- At ~2 messages a minute the 5-minute cache stays warm during the day.
- Check `usage.cache_read_input_tokens > 0` in the logs to confirm caching is working.

### Option B (the Claude Code part): nightly review job

`whatsapp-claude/nightly-review/run.sh`, triggered by cron or by an n8n Schedule → Execute Command node:

```bash
claude -p "$(cat prompts/review.md)" \
  --output-format json \
  --max-turns 15 \
  --allowedTools "Read,Write" \
  > "reports/$DAY/run.json"
```
```cron
15 2 * * * cd /srv/whatsapp-claude/nightly-review && ./run.sh >> log.txt 2>&1
```

How it works:
- **Input:** `conversations.jsonl`, yesterday's chats exported by n8n.
- **Output:** `reports/<date>/report.md`, with handoff rate and reasons, up to 15 bad answers quoted, missing FAQ knowledge, and a proposed diff to `system.md`.
- **Who acts on it:** a person reviews the diff and applies it. Claude never edits the live prompt itself.
- **Prompt:** the review instructions are in `nightly-review/prompts/review.md`, so anyone on the team can edit them.

### Option C (for comparison only, not recommended): real-time replies through Claude Code

This is what "move it to Claude Code" would literally mean: n8n Webhook → Execute Command → `claude -p` for every message (`whatsapp-claude/claude-code-realtime-not-recommended/reply.sh`):

```bash
echo '{"history":[...],"text":"..."}' | \
claude -p "Reply to the last customer WhatsApp message below. Output only the reply text.
$(cat)" \
  --append-system-prompt "$(cat ../prompts/system.md)" \
  --output-format json --max-turns 1 \
  --disallowedTools "Bash,Edit,Write,WebFetch,WebSearch" | jq -r '.result'
```

It would work for a demo. In production it means about 3,000 process starts a day, several seconds of latency each, and one person's subscription limits and machine as a single point of failure. A personal subscription is also not meant to serve customers. That's why it isn't recommended.

---

## 4. Verify and switch

1. **Shadow run (3–5 days).** In n8n, add a parallel branch after the webhook that also calls the Claude path and logs its reply next to the GPT reply. Customers still only get the GPT reply.
2. **Compare** about 200 sampled pairs for accuracy (invented facts?), tone, length, language and handoff behaviour. Also check p95 latency and cost per message from `usage`.
3. **Cut over gradually.** Route 10% of customers to Claude (for example, by hashing the customer ID), then 50%, then 100%. Watch the handoff rate and complaints.
4. **Record before and after:** monthly cost, p95 latency, handoff %.
5. **Turn on the nightly review** from day 1 of the shadow run. Its reports make the comparison faster.

## 5. Rollback

- Keep the OpenAI node and its credentials in the workflow, disabled, for at least 30 days.
- Rolling back means re-enabling that node and disabling the Claude HTTP node, or setting the traffic split to 0%. No data migration is involved, because n8n still owns the webhook, history and sending.
- The nightly review is independent. Stopping the cron job has no effect on customers.

## 6. Notes

- **Your numbers:** send the n8n export and last month's OpenAI invoice line, and I'll replace the estimated tokens and costs with real figures.
- **Not tested:** the files in `whatsapp-claude/` were written but **not run**. The syntax checks were blocked in this session, and nothing was called against the API. Test them on the shadow branch before relying on them.
- **Data protection:** customer phone numbers and messages count as personal data. Run the real-time path on an org Anthropic API account, not a personal login. The nightly review prompt uses customer IDs only.
