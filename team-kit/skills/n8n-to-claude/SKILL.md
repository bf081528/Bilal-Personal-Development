---
name: n8n-to-claude
description: The team's playbook for moving LLM-heavy automations (n8n, Make, Zapier) to Claude Code to cut per-call API costs: node-by-node keep/move decisions, working scripts with claude -p, a cost comparison, side-by-side testing and rollback. Load this whenever anyone shares an n8n workflow or export, describes an automation that calls OpenAI, Anthropic or Gemini APIs, asks how to reduce API spend, or asks whether to move an automation into Claude Code.
---

# n8n → Claude Code

Many teams run LLM steps inside n8n and pay per API call. When a person on the team already
has a Claude Code subscription, many of those workflows can run as headless Claude Code jobs instead.
Keep n8n for what it's great at (webhooks, triggers, simple data plumbing) and move the reasoning-heavy parts.

## Step 1: Understand the workflow
From the export JSON (or a description), list each node: trigger, inputs, LLM calls (model, prompt,
calls per run), outputs and side effects (emails sent, sheets written). Estimate runs per month and
the current API cost per month. If the user doesn't know, ask for the invoice line or estimate from
tokens and say it's an estimate.

## Step 2: Decide what moves
| Keep in n8n | Move to Claude Code |
|---|---|
| Webhooks, form triggers, real-time events | Batchable LLM work (summaries, drafting, classification) |
| Simple field mapping, CRM syncs | Multi-step reasoning, research with web search |
| Things non-devs edit visually | Anything with long prompts that keep changing |

Be honest about limits. A subscription is meant for a person's own work, so heavy, high-volume,
customer-facing production loads may still belong on the API. Flag workflows where that applies.
See `references/patterns.md` for the run patterns.

## Step 3: Build
Pick the simplest pattern that works:
- **Headless script**: `claude -p "<task>" --output-format json` inside a shell/Python script, run by cron
  or by n8n's Execute Command node. That hybrid keeps n8n's trigger and moves the LLM work.
- **Skill**: when humans run it on demand and the instructions should be shared by the team.
- **Scheduled task / `/loop`**: for recurring jobs on an always-on machine.

Write the actual files: the script, the prompt, and a README with how to run it. Put prompts in their own files so
non-devs can edit them.

## Check how headless runs are billed first
How Anthropic bills `claude -p` and the Agent SDK has changed during 2026. A planned move to separate credits at API
rates was announced, then paused, and newer reports say some plans include API credits for it. Before moving real
volume, run a small pilot (10-20 items), then check `/usage` and the account's billing page to see what the run counted
against. Put that number, not an assumption, in the cost comparison.

## Step 4: Verify and switch
Run old and new side by side for a few days on the same inputs, compare outputs, then switch off the
n8n LLM node. Record before/after cost.

## Output
Migration plan (table: node → keep/move → why), the code files, a cost estimate (before/after/month),
and a rollback note.

**Always include the implementation**, even when your recommendation is to keep the workflow as it is
(for example because the API cost is small or the volume would strain a subscription). Show what the
Claude Code version would look like: the script, the `claude -p` command and how it would be
triggered, written as real code or commands in fenced blocks, not described in prose. This also applies when
Claude Code only fits part of the job (e.g. a nightly batch analysis next to a real-time bot): show that
part's script. The team then decides with both options in front of them, and if the numbers change later
(more leads, a pricier model), the migration is ready to run.
