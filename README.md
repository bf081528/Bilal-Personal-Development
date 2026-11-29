# Bilal's AI Briefing System

Scheduled briefings (fired into Bilal's main Claude session) that research what's new in AI and Claude Code and email + push a short,
action-first brief to Bilal's phone. Each brief is tied to his YouTube network, Social Loom,
and his 26-30 person team.

## Schedule (Asia/Karachi)
| When | Slot | What you get |
|---|---|---|
| Daily ~08:40 | AI Radar | Anthropic/AI platform alerts (limits, pricing, models) + 2-3 AI changes that matter to *your* business + today's one move |
| Daily ~13:40 | Claude Code Dojo | One Claude Code technique applied to your pipeline + a team exercise |
| Daily ~18:20 | Automation Nudge | Commitment scoreboard + the next process to kill, with owner & steps |
| Sunday ~11:15 | R&D Sunday | Weekly CEO memo: boat-change check, team experiments, one decision |

## How it works
- `CLAUDE.md`: rules every briefing session follows (audience, format, boundaries, archiving).
- `context/bilal.md`: who you are and what your business is. **Keep this accurate; it drives quality.**
- `prompts/*.md`: what each slot does. Edit these to change a brief without touching the schedule.
- `memory/`: the sent-log (no repeats), commitments (accountability), and feedback.
- `playbook/automation-backlog.md`: the ranked list of what to automate next.
- `briefs/`: archive of every brief.

## Talking back
Open the notification and reply in that session: "done", "skip this kind of thing", or any new
info about your business. The session updates memory so the next brief adapts.

## Content Team Kit
`team-kit/` is a shareable Claude Code kit for content teams: 13 production skills, the Academy
training app, evals, ffmpeg/Modal recipes and a 30-day rollout playbook. Start at
[`team-kit/README.md`](team-kit/README.md). A build loop (every 5 hours) works through
[`team-kit/BUILD_PLAN.md`](team-kit/BUILD_PLAN.md) until it's complete.

