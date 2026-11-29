# Evals

Each case in `cases.json` is a realistic request plus checks for what a good answer contains.
`run_evals.py` installs the case's skill into a clean temp project, runs it headlessly with
`claude -p`, then asks a second Claude run to grade the output against the checks.

```bash
python3 evals/run_evals.py                 # all cases, 3 at a time
python3 evals/run_evals.py --only cold-email-qa-bad --parallel 1
```
Results land in `evals/results/<timestamp>/`: one folder per case (`output.md`, `grading.json`)
and `summary.md` with the pass rate, cost and failed checks.

Run it after changing a skill, and monthly as models change. A full run of 34 cases takes about
15-20 minutes with `--parallel 4` and uses a noticeable share of a plan's usage, so run it deliberately.

## History
| Date | Result | Notes |
|---|---|---|
| 2026-11-29 | 42/45 (93%) on 9 cases | Fixed: script endings, Spanish metadata too literal, n8n skill skipping the implementation when advising "keep" |
| 2026-11-29 | 13/13 cases fully passing | Re-ran the 3 fixed skills + 4 new skills; fixed channel-health leaving owners blank |
| 2026-11-29 | 34 cases (17 skills × 2), 157/157 checks on latest runs | Added edge cases; fixed weekly-ops-report (decision last, no backup-channel advice), Ramadan timing, n8n code-not-prose, thumbnail AI disclosure, cold-email 'already good' handling |

## Trigger tests
`python3 evals/run_triggers.py [skill ...]` checks whether each skill actually *loads* for realistic requests
(all skills installed together, as with the plugin). Prompts live in `evals/triggers/<skill>.json`.
Latest: 74/80 should-trigger hits, 41/42 near-misses correctly skipped (see `evals/triggers/results.md`).

| Date | Result | Notes |
|---|---|---|
| 2026-11-29 (v0.2.0) | Full single run: 155/157 (99%) on 34 cases | Fixed thumbnail word-count and GBP primary-category guidance; both re-run 5/5 |
