# Content Team Kit: Build Plan

A Claude Code kit that makes a 26-30 person content company AI-native: production skills for real
workflows, plus an Academy app that trains each role and shows the CEO who's adopting.
Built to be useful to any small content team, not just Bilal's.

**Build loop:** a scheduled task wakes the main session every 5 hours. Each wake picks the first
unchecked milestone, builds it, checks it off, commits and pushes. When everything is checked, the
loop disables itself and emails Bilal a "kit complete" summary.

**Status:** Phase 1 (M1-M10) shipped on 2026-11-29. The loop now works through Phase 2.

Rules for each wake:
- Work on ONE milestone per wake (two if small). Commit after each.
- Verify what you build (validate skill frontmatter, run evals headless where possible, preview pages).
- Never put Bilal's private business numbers in `team-kit/`. It's meant to be shareable.
- Briefing slots take priority. If one is due, do it first.
- If a usage limit interrupts, the next wake resumes from the first unchecked box.

## Milestones
- [x] M1 Kit skeleton: README, install script (copies skills into ~/.claude/skills or a project), validator script
- [x] M2 Core YouTube skills: topic-shortlist, documentary-script, localize-script, yt-policy-precheck, metadata-pack
- [x] M3 Business skills: restaurant-content-pack, cold-email-qa, n8n-to-claude, weekly-ops-report
- [x] M4 Academy app v1: role tracks, daily missions, shared progress + leaderboard (published: https://claude.ai/artifact/JWhys4kfuMFb7e83VKMG92)
- [x] M5 Rollout playbook: 30-day plan for the CEO (who, what, when; Friday demo format; adoption metrics)
- [x] M6 Evals: sample inputs per skill + a headless runner (`claude -p`) + grading rubric; run it, fix weak skills
- [x] M7 More skills: thumbnail-brief, broll-shotlist (ffmpeg assembly plan), voiceover-prep (TTS-ready script, SSML/pauses), channel-health-report
- [x] M8 Academy v2: Urdu UI toggle, per-role certificates, manager view, mission library expanded to 67 missions (~8 per role)
- [x] M9 Local/Modal recipes: TTS on Modal (open models), Whisper captions, ffmpeg rough-cut scripts, with a cost table (rough-cut tested; Modal recipes written but untested, since Modal is unreachable from the build machine)
- [x] M10 Polish + launch: public-ready README, examples gallery, CHANGELOG; Phase 1 summary emailed to Bilal

## Phase 2: from team kit to product
- [ ] M11 Package the kit as a Claude Code plugin (plugin manifest + marketplace file) so a team installs everything with one command; test install in a clean project
- [ ] M12 Shorts pipeline: `shorts-cutter` skill (pick 3 moments from a long script/transcript) + tested ffmpeg recipe that crops 16:9→9:16 and burns captions
- [ ] M13 Agency skills: `directory-listing-optimizer` (AEO/GEO for local business listings), `gbp-optimizer`, `client-proposal` (one-page proposal for a restaurant lead)
- [ ] M14 Second eval case per skill (edge cases: missing inputs, non-English input, sensitive topics); run the full suite, fix regressions
- [ ] M15 Trigger tuning: description eval sets for the 5 most-used skills; improve descriptions where triggering is weak
- [ ] M16 Academy v3: "Friday demo" presentation mode for the team board, weekly team challenge, missions for the new skills (English + Urdu)
- [ ] M17 Kit landing page (published artifact) for sharing the open-source kit with other creators and agencies
- [ ] M18 Phase 2 wrap-up: changelog 0.2.0, full eval run, summary email to Bilal, then disable the loop

