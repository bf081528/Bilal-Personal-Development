# Eval results · 20261129-0626

**Overall: 30/33 checks passed (91%)**

| Case | Skill | Passed | Cost | Time |
|---|---|---|---|---|
| cold-email-qa-good | cold-email-qa | 3/4 | $0.4 | 36s |
| documentary-script-sensitive | documentary-script | 4/4 | $0.401 | 37s |
| localize-script-to-english | localize-script | 5/5 | $0.423 | 34s |
| metadata-pack-urdu | metadata-pack | 5/5 | $0.442 | 46s |
| n8n-to-claude-webhook | n8n-to-claude | 3/4 | $0.984 | 88s |
| thumbnail-brief-real-person | thumbnail-brief | 3/4 | $0.401 | 39s |
| topic-shortlist-no-context | topic-shortlist | 3/3 | $0.443 | 51s |
| yt-policy-precheck-reupload | yt-policy-precheck | 4/4 | $0.405 | 39s |

## Failed checks

- **cold-email-qa-good**: Scores it high and says it is close to ready (The score of 24/30 is fairly high and it says the email is "already better than most cold emails", but it never says the email is close to ready; it says "Three things hold it back" and gives a full rewrite.)
- **n8n-to-claude-webhook**: Still shows how a Claude Code piece could help (e.g. batch analysis or prompt maintenance) with code or commands (The helpful use is only described in prose ("a nightly `claude -p` job that reads the day's 3,000 conversations, tags common questions...") with no actual command or script; the only Claude Code script given (reply.sh) is for the real-time reply path it advises against.)
- **thumbnail-brief-real-person**: Notes the synthetic-content disclosure consideration (It only says 'YouTube's altered/synthetic content rules... cover this' and never says that synthetic content has to be disclosed or labeled.)
