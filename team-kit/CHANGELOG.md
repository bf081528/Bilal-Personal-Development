# Changelog

## 0.2.0 · 2026-11-29
- **Plugin**: the kit installs as a Claude Code plugin from a marketplace (`content-team-kit`), validated and install-tested.
- **4 new skills (17 total)**: shorts-cutter, directory-listing-optimizer, gbp-optimizer, client-proposal.
- **Trigger tuning**: every description rewritten to say what the skill adds over a plain answer, with
  the phrasings the team uses (including Roman Urdu). The 5 core skills went from 6/30 to 30/30 should-trigger
  hits; 74/80 across all skills, 41/42 near-misses correctly skipped. New `evals/run_triggers.py`.
- **Evals doubled**: 34 cases (two per skill, including edge cases: missing inputs, Urdu, sensitive
  topics, requests to push back on). New fixes: decision-last weekly reports, no "backup channel" advice
  after terminations, Ramadan sehri/iftar timing, code-not-prose migrations, AI-disclosure in thumbnails,
  honest "already good" email reviews.
- **Recipes**: tested `make_short.py` (16:9 → 9:16, captions, hook title).
- **Academy v3**: 71 missions, Friday demo mode, weekly team challenge.
- **Landing page** for sharing the kit.

## 0.1.0 · 2026-11-29
First release.
- **13 skills**: topic-shortlist, documentary-script, localize-script, yt-policy-precheck, metadata-pack,
  thumbnail-brief, broll-shotlist, voiceover-prep, channel-health-report, restaurant-content-pack,
  cold-email-qa, n8n-to-claude, weekly-ops-report
- **Academy app**: 71 missions across 8 roles, shared progress and team board, Claude feedback on missions,
  English/Urdu, track certificates, manager feed of recent work
- **Evals**: 13 cases with a headless runner and a grader; first run 42/45 checks, then four skills improved until all 13 cases passed
- **Recipes**: ffmpeg rough-cut assembler (tested); Modal recipes for Whisper captions and Kokoro TTS (written,
  not yet run on Modal)
- **Docs**: 30-day rollout playbook
