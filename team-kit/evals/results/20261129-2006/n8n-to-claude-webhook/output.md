# WhatsApp GPT auto-reply: move it to Claude Code?

## Short answer

**No, not the live reply path.** This is a real-time, customer-facing bot handling about 3,000 messages a day (about 90,000 a month). That is the kind of workload that belongs on a **pay-per-call API**, not on a person's Claude Code subscription:

1. **Wrong kind of seat.** A Claude Code subscription is meant for one person's own work. A production bot answering customers all day and night is high-volume production traffic. It could hit the usage limits partway through the week, which would leave customers with no replies, and it falls outside what the subscription is for.
2. **Latency.** Each `claude -p` run starts a full agent process (CLI startup, loading tools and context) before it answers. That adds seconds to every reply compared with one direct API call. WhatsApp customers expect near-instant replies.
3. **Concurrency.** Messages come in bursts. A direct API call handles parallel requests easily. Starting dozens of CLI processes at the same moment on one box is fragile.
4. **The money is small anyway.** At this volume a small, fast model on the API costs tens of dollars a month (see the table). There's little to save by moving.

**What I recommend instead:**

| Part | Recommendation |
|---|---|
| Webhook, WhatsApp send/receive, routing | **Keep in n8n.** This is what n8n is good at. |
| The live GPT reply | **Keep it on an API.** If you want Claude, swap the OpenAI node for a Claude API call on `claude-haiku-5-5` (section A). It's a one-node change you can roll back. |
| Reviewing conversations: failed answers, missing FAQ entries, prompt fixes, escalations missed | **Move this to Claude Code.** Run it as one nightly batch job on a subscription seat (section B). It's a good fit: one run a day, long reasoning, and the prompt changes often. |

---

## 1. Node-by-node plan

I haven't seen your workflow export, so the nodes below are my guess at a typical setup. Send the JSON and I'll match it exactly.

| Node | Keep / move | Why |
|---|---|---|
| Webhook (WhatsApp Cloud API / Twilio / 360dialog) | Keep in n8n | Real-time trigger |
| Parse message, look up the customer's recent history | Keep in n8n | Simple data plumbing |
| **OpenAI chat node (reply)** | **Keep on an API.** Optionally switch it to the Claude API (A) | Customer-facing, real-time, high volume |
| Send WhatsApp reply | Keep in n8n | Side effect, simple |
| *(new)* Append each exchange to a JSONL log | Add in n8n | Gives the nightly review something to read |
| *(new)* Nightly conversation review | **Move to Claude Code** (B) | Batch reasoning, about 1 run a day |

---

## 2. Cost estimate (monthly, about 90,000 replies)

These are **estimates**. I assumed about 2,000 input tokens per reply (system prompt, FAQ and recent history) and about 200 output tokens. Check the real numbers against your OpenAI invoice or usage page and I'll redo the table.

| Option | Per-token price (in / out per 1M) | Est. monthly cost |
|---|---|---|
| Today: GPT-4o-mini (if that's your model) | ~$0.15 / $0.60 | **~$38** |
| Today: GPT-4o (if that's your model) | ~$2.50 / $10 | **~$630** |
| Claude Haiku 5.5 via API (A) | $0.10 / $0.50 | **~$27**, lower with prompt caching on the system prompt |
| Claude Sonnet 5.5 via API | $2 / $10 | ~$540 |
| Claude Code subscription for live replies | Seat price | Seat cost, but **not appropriate**: usage limits, latency, terms (see above) |
| Nightly review on Claude Code (B) | Existing seat | About $0 extra, one run a day |

Claude prices come from Anthropic's current price list. OpenAI prices are approximate and from memory. If you're on GPT-4o today, moving the live node to Haiku 5.5 on the API is where the real savings are, not Claude Code.

---

## A. Live reply: swap the GPT node for the Claude API (recommended if you want Claude)

In n8n, put an **HTTP Request** node in place of the OpenAI node (or use n8n's built-in Anthropic chat model node with the same settings).

**HTTP Request node**
- Method: `POST`
- URL: `https://api.anthropic.com/v1/messages`
- Headers: `x-api-key: {{$credentials.anthropicApiKey}}`, `anthropic-version: 2023-06-01`, `content-type: application/json`
- Timeout: 20 s, retry on fail: 2

**Body (JSON expression):**
```json
{
  "model": "claude-haiku-5-5",
  "max_tokens": 400,
  "thinking": { "type": "disabled" },
  "output_config": { "effort": "low" },
  "system": [
    {
      "type": "text",
      "text": "{{ $('Load prompt').item.json.system_prompt }}",
      "cache_control": { "type": "ephemeral" }
    }
  ],
  "messages": {{ JSON.stringify($json.history.concat([{ "role": "user", "content": $json.text }])) }}
}
```

- Read the reply from `{{ $json.content[0].text }}`. First check that `{{ $json.stop_reason }}` is `end_turn`. If it's anything else, send a short fallback message ("Thanks, a teammate will get back to you shortly") and flag the conversation for a human.
- Keep the system prompt identical for every message. Put the date, customer name and other per-message details into the user message, not the system prompt, so prompt caching keeps working. Caching only starts once the system prompt passes a minimum size, so a very short prompt won't cache.
- Thinking is turned off and effort set to `low` to keep replies fast. FAQ-style chat rarely needs more.

**Test it before wiring it in:**
```bash
curl -s https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-haiku-5-5",
    "max_tokens": 400,
    "thinking": {"type": "disabled"},
    "output_config": {"effort": "low"},
    "system": "You are the WhatsApp assistant for our shop. Be brief and friendly. If unsure, offer a human.",
    "messages": [{"role": "user", "content": "Hi, do you deliver on Sundays?"}]
  }' | jq -r '.content[0].text'
```

---

## B. The part that fits Claude Code: nightly conversation review

### B.1 n8n: log every exchange (add after the "Send reply" node)
Use an **Execute Command** node (self-hosted n8n), or write to a Google Sheet or database instead:
```bash
echo '{{ JSON.stringify({ts: $now.toISO(), phone_hash: $json.phone_hash, user: $json.text, bot: $json.reply}) }}' \
  >> /srv/whatsapp-bot/logs/$(date +%F).jsonl
```
Hash or mask phone numbers before you log them. The review doesn't need real numbers.

### B.2 `nightly-review/prompt.md` (non-developers can edit this file)
```markdown
You are reviewing yesterday's WhatsApp customer conversations for our support bot.

Input: logs/YESTERDAY.jsonl (one exchange per line: ts, phone_hash, user, bot).
Current bot system prompt: bot_prompt.md

Produce report/YESTERDAY.md with:
1. **Wrong or risky answers**: quote the exchange, explain the problem, give the correct answer.
2. **Questions the bot couldn't answer**: group by topic, with counts.
3. **Missed escalations**: customers who were angry, asked for a human, or mentioned refunds or legal issues.
4. **Proposed edits to bot_prompt.md**: an exact diff, at most 5 changes, each tied to examples above.
5. **Top 10 FAQ candidates** with suggested answers.

Do not edit bot_prompt.md yourself. Only propose changes.
```

### B.3 `nightly-review/run.sh`
```bash
#!/usr/bin/env bash
set -euo pipefail
cd /srv/whatsapp-bot

DAY=$(date -d yesterday +%F)
LOG="logs/$DAY.jsonl"
[ -s "$LOG" ] || { echo "no log for $DAY"; exit 0; }
mkdir -p report

PROMPT=$(sed "s/YESTERDAY/$DAY/g" nightly-review/prompt.md)

claude -p "$PROMPT" \
  --output-format json \
  --max-turns 30 \
  --allowedTools "Read,Write,Bash(jq:*),Bash(wc:*)" \
  > "report/$DAY.run.json"

jq -r '.is_error' "report/$DAY.run.json" | grep -q false \
  || { echo "review failed for $DAY"; exit 1; }
echo "report/$DAY.md written"
```

### B.4 Trigger
Use cron on an always-on machine that's logged in to the Claude Code seat:
```cron
15 6 * * * /srv/whatsapp-bot/nightly-review/run.sh >> /srv/whatsapp-bot/logs/review.log 2>&1
```
Or use an n8n **Schedule** trigger, then an **Execute Command** node that runs `run.sh`, then a node that posts `report/$DAY.md` to Slack or email.

---

## C. For completeness: live replies through `claude -p` (not recommended)

This is what the live path would look like if you moved it to Claude Code. It's here so you can see both options and test it on a handful of messages. **Don't put it on production traffic**, for the reasons at the top.

`realtime-claude-p-reference/reply.sh`, called by an n8n Execute Command node with the incoming message JSON on stdin:
```bash
#!/usr/bin/env bash
set -euo pipefail
IN=$(cat)                                   # {"phone_hash": "...", "text": "..."}
ID=$(jq -r .phone_hash <<<"$IN")
TEXT=$(jq -r .text <<<"$IN")
HIST="/srv/whatsapp-bot/history/$ID.txt"
touch "$HIST"

REPLY=$(timeout 25 claude -p \
  "Conversation so far:
$(tail -n 20 "$HIST")

Customer: $TEXT

Reply as the shop's WhatsApp assistant. Reply text only." \
  --append-system-prompt "$(cat /srv/whatsapp-bot/bot_prompt.md)" \
  --model haiku \
  --max-turns 1 \
  --allowedTools "" \
  --output-format json | jq -r .result) \
  || REPLY="Thanks for your message! A teammate will reply shortly."

printf 'Customer: %s\nBot: %s\n' "$TEXT" "$REPLY" >> "$HIST"
jq -n --arg r "$REPLY" '{reply: $r}'
```

Problems you'd hit: seconds of startup on every message, per-process load when messages arrive in bursts, and the subscription's usage limits running out partway through the week, at which point the fallback text is all customers get.

---

## 3. Verify and switch (for A)

1. **Shadow run, 3–5 days.** Fork the n8n flow after the webhook. The GPT branch keeps sending replies. The Claude branch only logs what it *would* have said.
2. Compare 100–200 pairs by hand, or feed both logs to the nightly review job to score them. Check accuracy, tone, escalations and reply length.
3. Switch about 10% of traffic (route on `phone_hash` modulo 10), then 100%.
4. Record the before and after cost from both providers' usage pages.

## 4. Rollback

- **A:** Keep the old OpenAI node in the workflow, disabled. To roll back, re-enable it and disable the HTTP Request node, then save. That takes under a minute. Keep the OpenAI key active for 30 days after the switch.
- **B:** The nightly job is read-only and doesn't affect live replies. To stop it, comment out the cron line.

## 5. Revisit if…
- Volume grows a lot, or you're on a pricey model: section A's savings grow with volume, and caching matters more.
- You want the bot to take actions (look up orders, book slots): that's still an API job, using tool use or Managed Agents, not a Claude Code seat.
