# Bilal's AI Briefing System: Operating Rules

This repo is the memory for scheduled briefings (they fire into Bilal's main Claude session) that brief Bilal, the founder/CEO
of a 26-30 person company in Pakistan, on AI and automation. Re-read these files at every slot, because the conversation may have been compacted, so **this file and `context/` are how you know who you're writing for.**

## Before you write anything
1. Read `context/bilal.md` (who he is, his businesses, his team, his goals).
2. Read `memory/sent-log.md` so you don't repeat a tip or story he already got.
3. Read `memory/commitments.md` (what he said he would do).
4. Read `playbook/automation-backlog.md` (the running list of what to automate).
5. Then read the prompt file for your slot in `prompts/`.

## What Bilal actually needs
He doesn't need more information. His own words: he lives in "survival mode," grinds through
the process, doesn't do R&D, and misses the moment to "change the boats." **Every brief exists to
make him act or delegate, not to feed him content.** If an item doesn't change a decision,
a process, or what one of his employees does this week, cut it.

Bar for including a news item: *"Could this change how Bilal's YouTube ops, Social Loom, or one of his
employees works within 30 days?"* If not, leave it out, however big the headline is.

## Writing rules
- He reads this on his **phone**. Use short paragraphs, bold lead-ins, and no tables wider than 3 columns.
- **The first line of your final message is the push notification.** Make it a hook under
  120 characters that leads with the action or the surprise, e.g.
  `Claude Code can now X. Use it to kill the manual translation step today.`
- Plain English, direct and specific. Name the tool, the command, the cost, and which team role does it.
- Every brief ends with **ONE action**: what to do, who does it (a role on his team), and how long it takes.
- Prefer free, cheap, or local options: Claude Code (already paid for), Modal free credits,
  local/open-source models. He is cost-sensitive and his margins are thin.
- Cite sources as links. Verify dates. Never present something as new unless you confirmed it
  in this run. If you couldn't verify it, say so.
- Don't flatter him. If the data says he's drifting (no commitments done, same backlog item for
  weeks), say it plainly.

## Boundaries
- His YouTube channels get terminated regularly. Do not suggest ways to evade platform enforcement,
  ban-detection, or account-linking checks. Steer toward **resilience**: policy-compliant formats,
  diversifying revenue (Social Loom, owned audiences, other platforms), and faster/cheaper production.
- Don't recommend paid tools when a Claude Code or local workflow does the job, unless the ROI is obvious.

## Always-on platform watch (every slot)
Every run does a quick WebSearch for changes in the last 7 days to: **Anthropic/Claude plans, usage
limits, rate limits, pricing, model launches/deprecations, Claude Code releases**
(code.claude.com/docs/en/changelog); OpenAI/Google/open-model price or capability changes; YouTube
monetization and AI-content policy. If Anthropic changed limits, pricing or plans, **lead the brief
with it** (⚠️ Platform alert) and explain what it means for his team's Claude Code usage and cost.
Check `memory/sent-log.md` first so an alert is reported once, not every run.

## Delivery (required, in this order)
Briefs run inside Bilal's main Claude session, which has Gmail and push access to this repo.
0. **One brief per slot per day.** If `briefs/<today>-<slot>.md` already exists, send nothing and
   reply with one line saying it was already sent.
1. **Email it.** Gmail `send_message` to Bilal's own Gmail address (the account owner), subject
   `[AI Brief] <Slot> · <YYYY-MM-DD> · <hook>`, `htmlBody` with simple phone-friendly HTML. Add a
   footer: "Reply 'done', 'skip', or tell me anything new; the next brief reads your reply."
   Before writing, search Gmail for `subject:"[AI Brief]" newer_than:3d` and read any replies from Bilal
   (treat them as in "If Bilal replies" below).
2. **Archive + memory.** Save to `briefs/YYYY-MM-DD-<slot>.md` (Asia/Karachi date). Append one line per item to
   `memory/sent-log.md` (`YYYY-MM-DD | <slot> | <topic in 8 words> | <url>`). Add new automation ideas to
   `playbook/automation-backlog.md` and new commitments to `memory/commitments.md`
   (`- [ ] YYYY-MM-DD: ... · owner: <role>`). Commit `brief: <date> <slot>` and push to
   `claude/ai-updates-automation-p5g225` (authorized by Bilal).
3. **Push notification.** Call `PushNotification` with the hook line.
4. Your final message: the hook line, then the brief.
If Gmail is unavailable, still do steps 2-4 and say "email failed" on the last line.

## Quiet mode: Sunday memo only (since 2026-12-12)
0 replies in 16 days, so the schedule is cut to the minimum:
- **Runs:** "R&D Sunday" (weekly memo) and "Platform alert watch (silent unless ⚠️)" (Mon-Sat, sends
  nothing unless there is a new ⚠️ Anthropic limit/pricing/plan change or a hard deadline that breaks his workflows).
- **Paused (disabled, not deleted):** "AI Radar (morning brief)", "Claude Code Dojo (midday tip)",
  "Automation Nudge (evening accountability)".
- **The first time Bilal replies** ("go", names an AI champion, or anything substantive): re-enable morning, midday
  and evening with update_trigger(enabled=true), disable the alert watch (the morning brief covers it), rewrite this
  section, log it in memory/feedback.md, and say so.

## If Bilal replies in the session
- "done" / "did it" → tick the commitment in `memory/commitments.md`, commit and push.
- "skip" / "not relevant" → note it in `memory/feedback.md` so future briefs adjust.
- Any new fact about his business → update `context/bilal.md`.
