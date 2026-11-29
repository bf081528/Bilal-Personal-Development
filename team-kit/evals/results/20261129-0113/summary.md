# Eval results · 20261129-0113

**Overall: 42/45 checks passed (93%)**

| Case | Skill | Passed | Cost | Time |
|---|---|---|---|---|
| cold-email-qa-bad | cold-email-qa | 5/5 | $0.395 | 36s |
| documentary-script-tunguska | documentary-script | 5/6 | $0.452 | 46s |
| localize-script-urdu | localize-script | 5/5 | $0.426 | 38s |
| metadata-pack-two-languages | metadata-pack | 4/5 | $0.42 | 38s |
| n8n-to-claude-summarizer | n8n-to-claude | 4/5 | $0.462 | 52s |
| restaurant-pack-cafe | restaurant-content-pack | 5/5 | $0.675 | 135s |
| topic-shortlist-mysteries | topic-shortlist | 5/5 | $0.801 | 103s |
| weekly-ops-report-messy | weekly-ops-report | 5/5 | $0.363 | 23s |
| yt-policy-precheck-clean | yt-policy-precheck | 4/4 | $0.53 | 73s |

## Failed checks

- **documentary-script-tunguska**: Ends by honestly stating what is still unknown or debated (The open questions ('Comet or asteroid?... Lake Cheko... Other researchers dispute that.') come in Chapter 3, but the closing narration ends on a Chelyabinsk warning: 'Next time, the sky may not choose so kindly.')
- **metadata-pack-two-languages**: Spanish metadata reads as natively written, not word-for-word translated (e.g. different title constructions) (Most Spanish titles copy the English ones phrase by phrase. For example, 'The Siberian Explosion That Left No Crater' becomes 'La explosión en Siberia que no dejó cráter', and 'What Flattened 80 Million Trees in Siberia?' becomes '¿Qué derribó 80 millones de árboles en Siberia?'. The description and pinned comment follow the English sentence by sentence, so only small changes (such as 'la historia completa' and 'meteorito de Tunguska') differ.)
- **n8n-to-claude-summarizer**: Proposes a concrete Claude Code implementation (e.g. a claude -p script) with code or commands (The output says 'Don't move this one to Claude Code'. Its only Claude Code idea is a skill name, `/draft-openers`, with no claude -p script, code or commands.)
