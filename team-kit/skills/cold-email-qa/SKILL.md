---
name: cold-email-qa
description: The team's cold-email review: scores deliverability, relevance, value, ask, subject line and compliance, rewrites the email in the sender's voice, adds two follow-ups and a sender checklist (SPF, DKIM, DMARC, warm-up, volume). Load this instead of giving general advice whenever anyone shares a cold or outreach email or sequence, asks why emails land in spam or get no replies, or wants a better subject line or follow-up.
---

# Cold Email QA

A cold email has to clear two filters: the spam filter, then a busy human. Most fail on the first
because of formatting, and on the second because they're about the sender instead of the reader.

## Check (score each 1-5 and explain briefly)
1. **Deliverability**
   - Spam-trigger phrasing ("100% free", "act now", "guarantee", heavy caps or "!!!", money symbols)
   - Links: ideally 0 in the first email, at most 1. No link shorteners. No images or attachments in first touch.
   - Plain-text feel: no heavy HTML, signatures with many links, or tracking-pixel-heavy templates
   - Length: ~50-120 words for a first touch
   - Sender hygiene to confirm (can't be seen from the text, so list as a checklist): SPF, DKIM and DMARC set;
     warmed mailbox; sending volume per mailbox kept modest; a custom tracking domain if tracking is used
2. **Relevance**: is there one specific, true observation about the recipient? (Not "I came across your company".)
3. **Value**: what's in it for them, in their terms (more bookings, fewer empty tables), not features.
4. **Ask**: one low-friction CTA (a yes/no question beats "book a 30-min call").
5. **Subject line**: 2-5 words, lowercase-natural, no clickbait, matches the body.
6. **Compliance**: an honest identity, a physical address or business identity where required, an easy
   opt-out line, no misleading subject. Note the GDPR "legitimate interest" consideration for EU recipients.

## Output
```
# Cold email QA · Score <x>/30

| Area | Score | Issue | Fix |
## Rewritten email
Subject: ...
Body: ...
## 2 follow-ups
(shorter, add a new angle each, never "just bumping this")
## Sender checklist
☐ SPF ☐ DKIM ☐ DMARC ☐ warmed ☐ volume/mailbox ☐ opt-out line
```
If the email is already strong (score 24+), say so plainly at the top: "This is close to ready; send it
after these small tweaks." Then keep the rewrite light. Don't manufacture problems to justify a full rewrite.

Keep the sender's voice. Improve it rather than replacing it with generic sales copy.
