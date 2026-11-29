# Restaurant-leads first-line workflow: should it move?

## Short answer

**Don't move this one to Claude Code. Keep it in n8n on a pay-per-call API and make it cheaper.** You can get from about $40/month down to about $2–6/month in an afternoon, and nothing about how the workflow runs has to change.

Why not Claude Code:
- **It's an unattended production job.** It runs every day with nobody watching, makes about 6,000 generations a month, and its output feeds customer-facing outreach. A Claude Code subscription is meant for one person's own work. A scheduled sales-outreach pipeline is the kind of load that belongs on the API, and running it on someone's seat would also use up their own usage limits.
- **The savings are small.** At $40/month the most you could save is about $480 a year. That doesn't pay for a new always-on machine, a new failure point, or tying the job to one person's login.
- **The task is easy.** Writing one first line from a few lead fields doesn't need a gpt-4-class model, multi-step reasoning or tools. This is where the money is going.

## Where the $40 goes (estimate)

| Item | Value |
|---|---|
| Runs | 1/day, about 30/month |
| LLM calls | 200/run, about 6,000/month |
| Tokens | about 600/call, about 3.6M/month (I assumed roughly 500 input and 100 output per call) |
| Implied price | about $11 per 1M tokens, which fits gpt-4-turbo-class pricing |

The cost is almost entirely **model choice × one call per row with the full prompt repeated every time**.

## Migration plan (node by node)

| Node | Keep / change | Why |
|---|---|---|
| Cron 8:00 | **Keep** | Simple trigger, and n8n handles it well. |
| HTTP, read Sheet | **Keep.** Optionally swap to the native Google Sheets node and filter `first_line IS EMPTY` | Only unprocessed rows get sent, so a retry or re-run never pays twice. |
| OpenAI, 1 call/row, gpt-4-class | **Change**: small model and 20 rows per call | This is about 90% of the saving (details below). |
| Google Sheets, write back | **Keep** | Plain data mapping. |
| *(new)* IF / error branch | **Add** | Flag rows where the model returned nothing or invalid JSON, instead of writing blanks. |

### Change 1: use a small model (largest saving)
Switch the OpenAI node from the gpt-4-class model to the current "mini" tier, such as gpt-4.1-mini or gpt-4o-mini. If you'd rather use Anthropic, use the HTTP Request node or n8n's Anthropic node with Claude Haiku. A one-sentence personalized opener is well within what these models do well.

Rough monthly cost for 3.6M tokens. These are approximate list prices, so check each provider's pricing page before deciding:

| Model tier | Approx. $/month |
|---|---|
| Current gpt-4-class | ~$40 |
| OpenAI mini tier | ~$1–2 |
| Claude Haiku tier | ~$5–6 |

### Change 2: send 20 rows per call instead of 1
Right now the system prompt and instructions are paid for 200 times a day. Batching cuts that to 10 calls a day and also makes the run faster.

In n8n, put a **Loop Over Items** (Split in Batches) node with batch size 20 in front of the LLM node. Use a Code node to turn each batch into one JSON array, and ask for JSON back:

```text
SYSTEM:
You write the opening line of a cold email to a restaurant owner.
Rules: one sentence, max 25 words, reference one concrete detail from the lead
(cuisine, neighborhood, a review theme, a recent opening). No flattery clichés,
no "I hope this finds you well", no exclamation marks. If there is no usable
detail, return "" for that lead.

Return ONLY JSON: [{"row_id": <id>, "first_line": "<text>"}, ...]
one object per input lead, same order.

USER:
<JSON array of 20 leads: row_id, name, city, cuisine, notes>
```

After the LLM node, a Code node parses the JSON and maps `row_id` back to the sheet rows. Rows that are missing or come back empty go to the error branch.

### Optional: Batch API for another ~50% off
OpenAI's and Anthropic's Batch APIs charge about half price but can take up to 24 hours. To use them, start the job in the evening and have the 8:00 run only collect the results and write them to the sheet. At these volumes that saves about $1/month, so it's only worth it if you're already restructuring.

## Before / after

| | Before | After (mini model + batching) |
|---|---|---|
| LLM calls/day | 200 | 10 |
| Model | gpt-4-class | mini / Haiku tier |
| Est. cost/month | ~$40 | **~$2–6** |
| Run time | 200 sequential calls | about 10 calls |
| Re-run safety | re-pays for every row | only empty rows get processed |

## Rollout and verification

1. **Duplicate the workflow** and keep the original as is. In the copy, write to a new column, `first_line_v2`.
2. **Run both for 3–5 days** on the same rows. Have whoever sends the emails blind-rate about 30 pairs. Keep the change if v2 is as good or better on most of them.
3. **Check the cost** in the OpenAI usage dashboard after a few days of runs.
4. **Switch over**: point the new workflow at the real `first_line` column, then deactivate the old one. Don't delete it.

**Rollback:** reactivate the original workflow. Nothing else changes: same sheet, same trigger, same credentials. If quality is fine but a lead type falls short, switch back to the larger model for just those rows with an IF node, for example rows with sparse notes.

## When Claude Code would be worth it

Revisit this if the job grows beyond writing one line. Two examples:
- researching each restaurant on the web (menu, reviews, news) before writing
- a person reviewing and editing drafts in the morning

In that case the right setup is n8n hybrid or a team skill:
- n8n keeps the trigger and the sheet I/O.
- A Claude Code skill (`/draft-openers`) does the research and drafting **while someone on the team runs it as part of their own morning workflow and reviews the output**.

That's normal individual use of a seat. An unattended cron job that sends outreach copy is not, and it should stay on the API.
