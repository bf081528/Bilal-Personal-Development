---
name: yt-policy-precheck
description: The team's pre-upload YouTube risk review: checks a video's title, thumbnail, script, footage sources, tags and AI use against monetization and policy rules (inauthentic and reused content, misleading metadata, synthetic-content disclosure, advertiser-friendly guidelines, copyright) and returns a Go / Fix first / Don't upload verdict with exact fixes. Load this instead of answering from memory whenever anyone asks if a video is safe to upload or monetize, worries about demonetization, limited ads, strikes, reused content or terminations, asks whether to tick the AI disclosure box, or wants a check before uploading.
---

# YouTube Policy Pre-check

The cheapest strike is the one that never happens. This skill reviews a video package before upload
and returns specific, fixable risks. It's a risk review against YouTube's published policies, not a
way around enforcement. The goal is content that clearly deserves to be monetized.

## Inputs
Any of: script, title, description, tags, thumbnail concept, list of footage/music sources, and
whether AI voice or AI visuals are used. Work with what's given, and list what you couldn't check.

## Check against
Read `references/policy-checklist.md` for the detailed checklist. In short:
1. **Inauthentic content** (formerly "repetitious"): mass-produced, templated, or barely varied videos;
   AI narration over stock footage with no added value. Ask what this video adds that others don't.
2. **Reused content**: others' footage or narration without significant original commentary or transformation.
3. **Misleading metadata**: title/thumbnail promising something the video doesn't deliver.
4. **Altered or synthetic content disclosure**: realistic AI-generated depictions of real people/events
   need the disclosure toggle.
5. **Advertiser-friendly guidelines**: violence, tragedy, shocking content, sensitive events, profanity in the first 30s.
6. **Harmful misinformation**: medical, election, or "proven" claims about conspiracies.
7. **Copyright**: music, footage and images without a license, public domain status or fair-use transformation.

Policies change. If web search is available, check YouTube's current policy pages and note anything
updated in the last 90 days.

## Output
```
# Pre-upload check · <title> · Verdict: ✅ Go / ⚠️ Fix first / ⛔ Don't upload

## Risks found
| Severity | Area | What we found | Fix |
|---|---|---|---|
| High | Misleading metadata | Title says "Proof aliens built X"; script says theory | Retitle: "Why some believe..." |

## Value-add check
One paragraph: what makes this video original. If the answer is "nothing", that's the top risk.

## Disclosure
Whether to tick "altered or synthetic content", and why.

## Not checked
Anything missing from the inputs (e.g., music licenses).
```
Be specific: quote the line and give the replacement. A vague warning doesn't help the uploader.
