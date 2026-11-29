# 30-Day Rollout Playbook

For the founder or team lead of a 10-50 person content company. The goal is that by day 30, every
person uses Claude Code for at least one real task every day, and you can see it.

You don't need everyone to become a developer. You need every role to hand its most repetitive
task to a skill.

## Roles in the rollout
| Who | Job during rollout |
|---|---|
| **You (founder)** | Decide, unblock, show up to Friday demos. Don't do the setup yourself. |
| **AI champion** | The most curious technical person. Owns installs, the kit, and helping people when they get stuck. Give them ~50% of their time for 30 days. |
| **Team leads** | Assign one skill + one Academy mission per person per week. Send the weekly report. |
| **Everyone** | One Academy mission a day (15 minutes). |

## Week 0: Before you announce (2-3 days, AI champion)
- [ ] Claude Code seats decided: who needs which plan. Start people on the smallest plan and upgrade the
      heavy users after 2 weeks of real usage data. Set a monthly extra-usage cap so nobody gets surprise bills.
- [ ] Kit installed and tested on the champion's machine (`./scripts/install.sh`, `python3 scripts/validate_skills.py`).
- [ ] Academy page shared with the whole team with **"can use" (interact) access**, so they can save progress.
- [ ] A shared folder for outputs (scripts, packs, reports) that leads can review.
- [ ] One 20-minute demo prepared: the champion runs `yt-policy-precheck` and `restaurant-content-pack`
      live on real work. Seeing a real result convinces people faster than any slide.

## Week 1: Everyone gets set up
| Day | What happens |
|---|---|
| Mon | 30-min kickoff: the demo, why we're doing it ("more output per person, so we can pay people better"), how the Academy works. |
| Mon-Tue | Everyone completes F1 and F2 (install Claude Code, install skills). The champion sits with anyone stuck. |
| Wed-Thu | Everyone completes F3: hand Claude one task from yesterday. |
| Fri | **First demo (30 min):** 4-5 people show their F3 result in 3 minutes each. Celebrate minutes saved. |

**Week 1 target:** 100% of people have finished F1-F3. Check the Team board.

## Week 2: Role missions
- Leads assign the first two role missions per person.
- The champion runs `n8n-to-claude` on the single most expensive automation (mission D1).
- **Fri demo:** the best time saving of the week, plus one thing that didn't work and why.

**Week 2 target:** 70%+ active this week on the Team board. API cost of one workflow measured before migration.

## Week 3: Replace one process per team
Each team picks **one process to kill** and fully automates it:
- Content: daily topic shortlist on a schedule (C2), so the founder stops picking topics
- Scripts → translation: script + localization + QA as one flow
- Uploads: metadata pack + policy pre-check as the standard upload checklist
- Restaurant content: a client month in one sitting (R1)
- Outreach: QA'd templates + reply sorting (O1, O5)

**Fri demo:** each team shows before/after (time per unit, quality notes).

## Week 4: Make it stick
- Leads send `weekly-ops-report` every Friday, including the "AI adoption" section.
- The champion builds the first **new** skill from the team's most repeated request (D4).
- Decide which roles get bigger plans based on actual usage.
- **Retro:** what to keep, what to drop, which process to kill next month.

## Metrics to watch (one line each in the weekly report)
| Metric | Where it comes from | Good by day 30 |
|---|---|---|
| People active this week | Academy Team board | 80%+ |
| Missions completed | Academy Team board | 10+ per person |
| Hours saved (self-reported) | Academy Team board | trending up week over week |
| Output per person | Your own numbers (videos/week, client packs/week, emails/week) | up vs. day 0 |
| LLM API spend | Invoices | down after migrations |
| Policy issues (limited ads, claims, strikes) | YouTube Studio | down or zero |

Self-reported hours are rough. **Output per person** is the number that matters. Measure it on day 0.

## Friday demo format (30 minutes, every week)
1. Scoreboard (2 min): Team board numbers.
2. Show & tell (20 min): 4-5 people, 3-4 minutes each, showing a real result, the prompt or skill they used, and the time saved.
3. One failure (5 min): something that didn't work. This keeps it honest and teaches the most.
4. Next week (3 min): the process each team kills next.

## Common failure modes
- **The founder does the setup.** You get pulled back into operations. Delegate it to the champion.
- **"Try AI sometime."** Vague encouragement produces nothing. Give a specific mission, a specific day and a demo.
- **No measurement.** If you don't measure output per person on day 0, you can't show the gain.
- **Ignoring quality.** Leads must review AI-assisted work the same as any other work.
  Skills include QA steps for a reason.
- **Platform risk.** Faster production is not a reason to mass-produce near-identical videos. That's the
  fastest route to demonetization. Use the time saved for better research and original angles.
