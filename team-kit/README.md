# Content Team Kit

**Claude Code skills and a training Academy for small content teams:** faceless YouTube networks,
multilingual channels, and agencies that make content for local businesses.

Most teams adopt AI in a scattered way: one person uses it well and everyone else pastes things into a chat.
This kit gives every role the same tested workflows, inside Claude Code, and a daily practice habit so
adoption actually happens.

## What's inside
| Folder | What it is |
|---|---|
| `skills/` | Installable Claude Code skills, one per real workflow |
| `academy/` | The Academy web app: role tracks, daily missions, team leaderboard |
| `docs/` | Rollout playbook for the team lead / CEO |
| `evals/` | Test prompts and a runner to check the skills still work |
| `scripts/` | Install and validation scripts |

## Skills
| Skill | Who uses it | What it does |
|---|---|---|
| `topic-shortlist` | Content lead | Scored daily topic shortlist per language, so the CEO stops picking topics |
| `documentary-script` | Scriptwriters | Retention-structured documentary script with sourced facts |
| `localize-script` | Translators | Cultural adaptation per language, not literal translation, with a QA pass |
| `yt-policy-precheck` | Upload manager | Flags monetization/policy risks before upload |
| `metadata-pack` | Upload manager | Titles, description, tags and chapters per language |
| `restaurant-content-pack` | Agency ops | A month of social posts for a restaurant from its menu and vibe |
| `directory-listing-optimizer` | Agency / SEO | Listing pages built to be quoted by Google and AI assistants (AEO/GEO), with JSON-LD |
| `gbp-optimizer` | Agency / local SEO | Google Business Profile audit, rewritten description, posts, review replies |
| `client-proposal` | Sales | One-page proposal in the client's language, with tiers and a WhatsApp version |
| `cold-email-qa` | Outreach | Checks a cold email for deliverability, clarity and compliance |
| `n8n-to-claude` | Devs / AI champion | Turns an n8n workflow export into a Claude Code script or skill |
| `weekly-ops-report` | Team leads | Weekly report from raw notes/metrics, with one decision for the CEO |
| `thumbnail-brief` | Editors / designers | Three distinct thumbnail concepts with a designer brief and A/B plan |
| `broll-shotlist` | Editors | Timed shot list with sources, licenses and an ffmpeg rough-cut plan |
| `voiceover-prep` | Voice / editors | TTS-ready script: spoken numbers, pronunciation guide, pauses, SSML, chunks |
| `channel-health-report` | Channel managers | Multi-channel weekly health check ranked by what needs action |
| `shorts-cutter` | Editors / upload | Best 30-60s moments from a long video, with exact cut commands |

More skills land as the build plan progresses (see `BUILD_PLAN.md`).

## Install
**As a plugin (recommended, Claude Code 2.1.275+):** in Claude Code run
```
/plugin install content-team-kit --marketplace bf081528/Bilal-Personal-Development
```
Everyone gets every skill and updates with `claude plugin update content-team-kit`.

**Or copy the skills directly:**
```bash
git clone <this repo> && cd <repo>/team-kit
./scripts/install.sh            # installs every skill into ~/.claude/skills (personal)
./scripts/install.sh --project /path/to/project   # or into one project's .claude/skills
./scripts/install.sh topic-shortlist localize-script   # or only some skills
```
Then in Claude Code, type `/` and you'll see the skills, or just describe the task; Claude picks the
right skill from its description.

## Check the skills
```bash
python3 scripts/validate_skills.py   # checks every SKILL.md has valid frontmatter and stays lean
```

## License
MIT. Use it, fork it, adapt it for your team.
