# Trigger test results

| Skill | Should-trigger hit | Near-miss correctly skipped |
|---|---|---|
| broll-shotlist | 4/4 | 2/2 |
| channel-health-report | 4/4 | 2/2 |
| client-proposal | 4/4 | 2/2 |
| cold-email-qa | 2/4 | 2/2 |
| directory-listing-optimizer | 4/4 | 2/2 |
| documentary-script | 6/6 | 4/4 |
| gbp-optimizer | 4/4 | 2/2 |
| localize-script | 6/6 | 4/4 |
| metadata-pack | 4/4 | 2/2 |
| n8n-to-claude | 4/4 | 2/2 |
| restaurant-content-pack | 6/6 | 4/4 |
| shorts-cutter | 3/4 | 2/2 |
| thumbnail-brief | 4/4 | 2/2 |
| topic-shortlist | 6/6 | 4/4 |
| voiceover-prep | 4/4 | 2/2 |
| weekly-ops-report | 3/4 | 2/2 |
| yt-policy-precheck | 6/6 | 3/4 |

## Misses

- **cold-email-qa** missed: "why is nobody replying to our outreach? here's the email" (loaded: none)
- **cold-email-qa** missed: "better subject line for this cold email to cafes?" (loaded: none)
- **shorts-cutter** missed: "shorts banao is video se, transcript neeche hai" (loaded: none)
- **weekly-ops-report** missed: "weekly update for leadership from these notes: ..." (loaded: none)
- **yt-policy-precheck** false trigger: "our channel got terminated, write an appeal email" (loaded: yt-policy-precheck)

## Notes
- First realistic run (before the description rewrite), on the 5 core skills: should-trigger hits were
  documentary-script 5/6, localize-script 1/6, restaurant-content-pack 0/6, topic-shortlist 0/6,
  yt-policy-precheck 0/6. Claude answered from general knowledge instead of loading the team's skill.
- Fix: every description now leads with what the skill adds over a plain answer ("the team's standard ...
  Load this instead of ... whenever ..."), plus the phrasings the team actually uses, Roman Urdu included.
- After the rewrite: 74/80 should-trigger hits and 41/42 near-misses correctly skipped across all 17 skills.
- Most remaining misses are prompts that refer to content that wasn't included ("here's the email",
  "transcript neeche hai"). Claude asks for the content first, which is the right behavior.
- The skill-creator `run_eval` harness reported near-zero triggering because it registers each skill alone as a
  slash command. `run_triggers.py` installs all skills together, as the plugin does, and is the number to trust.
