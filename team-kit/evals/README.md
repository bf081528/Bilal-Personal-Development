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

Run it after changing a skill, and monthly as models change. A full run of 13 cases costs a few dollars
of usage and takes about 5-10 minutes with `--parallel 3`.

## History
| Date | Result | Notes |
|---|---|---|
| 2026-11-29 | 42/45 (93%) on 9 cases | Fixed: script endings, Spanish metadata too literal, n8n skill skipping the implementation when advising "keep" |
| 2026-11-29 | 13/13 cases fully passing | Re-ran the 3 fixed skills + 4 new skills; fixed channel-health leaving owners blank |
