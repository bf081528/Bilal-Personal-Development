# Run patterns

## 1. Headless one-shot
```bash
claude -p "Summarize today's new leads in leads.csv and draft a follow-up for each. Write drafts to out/drafts.md" \
  --output-format json --max-turns 20 > run.json
```
- Restrict tools for unattended runs: `--allowedTools "Read,Write,Bash(python3:*)"`
- Exit code and JSON result let a wrapper script or n8n check success.

## 2. n8n hybrid
n8n trigger (webhook/cron) → Execute Command node runs `claude -p ...` with input passed through a file → n8n
reads the output file and continues (send email, update sheet).

## 3. Cron on an always-on machine
```cron
41 8 * * * cd /srv/automations/topic-shortlist && ./run.sh >> log.txt 2>&1
```

## 4. Skill + human trigger
Package the prompt as a skill in the team skills repo; people run it from Claude Code with `/skill-name`.

## Cost note
How headless (`claude -p`) runs are billed has changed during 2026. Pilot first and read `/usage` before trusting any estimate.
Compare: (API cost per run × runs/month) vs. using existing seats. Watch subscription usage limits;
if a job would exhaust a person's weekly limit, keep it on the API or split it across off-peak hours.
