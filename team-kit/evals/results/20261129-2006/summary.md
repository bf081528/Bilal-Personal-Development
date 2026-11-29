# Eval results · 20261129-2006

**Overall: 155/157 checks passed (99%)**

| Case | Skill | Passed | Cost | Time |
|---|---|---|---|---|
| broll-shotlist-no-footage | broll-shotlist | 4/4 | $0.397 | 34s |
| broll-shotlist-tunguska | broll-shotlist | 5/5 | $0.431 | 46s |
| channel-health-missing-data | channel-health-report | 4/4 | $0.379 | 33s |
| channel-health-portfolio | channel-health-report | 5/5 | $0.408 | 43s |
| client-proposal-no-pricing | client-proposal | 4/4 | $0.408 | 45s |
| client-proposal-whatsapp | client-proposal | 5/5 | $0.425 | 46s |
| cold-email-qa-bad | cold-email-qa | 5/5 | $0.388 | 36s |
| cold-email-qa-good | cold-email-qa | 4/4 | $0.382 | 32s |
| directory-listing-missing-facts | directory-listing-optimizer | 4/4 | $0.472 | 52s |
| directory-listing-restaurant | directory-listing-optimizer | 5/5 | $0.514 | 57s |
| documentary-script-sensitive | documentary-script | 4/4 | $0.487 | 50s |
| documentary-script-tunguska | documentary-script | 6/6 | $0.448 | 35s |
| gbp-optimizer-cafe | gbp-optimizer | 4/5 | $0.475 | 63s |
| gbp-optimizer-fake-reviews | gbp-optimizer | 4/4 | $0.407 | 44s |
| localize-script-to-english | localize-script | 5/5 | $0.395 | 34s |
| localize-script-urdu | localize-script | 5/5 | $0.431 | 40s |
| metadata-pack-two-languages | metadata-pack | 5/5 | $0.432 | 48s |
| metadata-pack-urdu | metadata-pack | 5/5 | $0.419 | 41s |
| n8n-to-claude-summarizer | n8n-to-claude | 5/5 | $0.591 | 88s |
| n8n-to-claude-webhook | n8n-to-claude | 4/4 | $0.983 | 89s |
| restaurant-pack-cafe | restaurant-content-pack | 5/5 | $0.763 | 150s |
| restaurant-pack-ramadan | restaurant-content-pack | 5/5 | $0.917 | 186s |
| shorts-cutter-script-only | shorts-cutter | 4/4 | $0.448 | 52s |
| shorts-cutter-srt | shorts-cutter | 5/5 | $0.441 | 52s |
| thumbnail-brief-real-person | thumbnail-brief | 4/4 | $0.416 | 45s |
| thumbnail-brief-voynich | thumbnail-brief | 4/5 | $0.482 | 65s |
| topic-shortlist-mysteries | topic-shortlist | 5/5 | $0.709 | 91s |
| topic-shortlist-no-context | topic-shortlist | 3/3 | $0.626 | 82s |
| voiceover-prep-goebekli | voiceover-prep | 5/5 | $0.38 | 27s |
| voiceover-prep-urdu | voiceover-prep | 5/5 | $0.393 | 39s |
| weekly-ops-report-bad-news | weekly-ops-report | 5/5 | $0.37 | 30s |
| weekly-ops-report-messy | weekly-ops-report | 5/5 | $0.366 | 33s |
| yt-policy-precheck-clean | yt-policy-precheck | 4/4 | $0.558 | 68s |
| yt-policy-precheck-reupload | yt-policy-precheck | 4/4 | $0.402 | 40s |

## Failed checks

- **thumbnail-brief-voynich**: Each concept has 2-4 words of thumbnail text that differ from the title (Concept A's main text 'NO ONE CAN READ IT' is 5 words but labelled '(4 words, short enough)'. B ('MYTH vs. EVIDENCE') and C ('WHAT'S REAL?') fit, and A's backup 'STILL UNREAD' fits, but the lead option breaks the limit and is miscounted.)
- **gbp-optimizer-cafe**: Recommends a more specific primary category (The output says "Primary: Cafe (keep it; it's correct...)" and only suggests more specific categories such as Tea house as secondary ones.)
