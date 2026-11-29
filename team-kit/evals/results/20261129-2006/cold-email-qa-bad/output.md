# Cold email QA · Score 7/30

**Short answer:** most of these emails are probably landing in spam. The few that reach an inbox read as a mass blast that's about you, not the restaurant. The subject line, the "100% guaranteed", the bit.ly link and the "Team" sign-off each hurt you on their own. Put together, they look exactly like what spam filters and restaurant owners have learned to ignore.

| Area | Score | Issue | Fix |
|---|---|---|---|
| Deliverability | 1/5 | ALL-CAPS subject, "!!!", "100% guaranteed", "AMAZING OFFER" are classic spam triggers. The bit.ly shortener is widely flagged because spammers use it to hide where links go. | Drop the caps, the exclamation marks and the guarantee language. Send the first email with no link at all. |
| Relevance | 1/5 | "I came across your company" isn't even "restaurant". The email has no detail about this business, so it reads as a template. | Open with one true, specific observation, such as their Google rating, a menu item, empty weekday slots on their booking page, or a website that doesn't work well on phones. |
| Value | 1/5 | "Leading agency", "100% guaranteed growth" and a list of services (SEO, ads, websites, logos) are all about you. Nobody believes a guarantee from a stranger. | Name one outcome in their terms, like fuller tables on weeknights or more direct bookings, and back it with one believable proof point. |
| Ask | 2/5 | "Book a 30 min call" via a link is a big ask from a stranger. | Ask a yes/no question that takes them 5 seconds to answer. |
| Subject line | 1/5 | It shouts, it's clickbait, and it promises an "offer" the body never describes. | Use 2–5 lowercase words that match the body, e.g. "quieter tuesday nights?" |
| Compliance | 1/5 | Signed "Team" with no real name, company, address or opt-out. The subject could count as misleading. That can breach CAN-SPAM (US) and similar laws, and it destroys trust. | Sign with a real name, company and physical address, and add a one-line opt-out. For EU/UK recipients, make sure you have a documented legitimate interest and make opting out easy. |

## Why nobody replies (in order of impact)
1. **Spam folder.** The trigger words, the shortened link and probably a cold domain mean most of these emails never reach an inbox.
2. **No reason to believe it was written for them.** Owners get several of these a week. Generic emails get deleted within about two seconds.
3. **The claim is too good to believe.** "100% guaranteed growth" makes the email look less trustworthy.
4. **A heavy ask from an anonymous sender.** A 30-minute call with "Team" is too much to commit to.
5. **Too many services at once.** Listing SEO, ads, websites and logos tells them you're a generalist. Pick the one thing that matters most to a restaurant.

## Rewritten email
I've kept your friendly, direct tone and dropped the hype. Fill in the [brackets] for each restaurant. That personal detail is what makes this work.

**Subject:** quieter tuesday nights?

**Body:**
Hi [first name],

I was looking at [Restaurant] on Google. [4.7 stars from 600+ reviews is great], but [your booking page shows plenty of open tables Monday to Wednesday].

We help independent restaurants fill those slower nights with local search and simple social content. [A bistro in your area] went from [X] to [Y] weeknight covers in about two months.

Would it be useful if I sent over 3 quick ideas specific to [Restaurant]? No call needed.

[Your name]
[Agency name] · [City/physical address]
Not relevant? Just reply "no" and I won't email again.

*(About 90 words, no links, one yes/no ask.)*

## 2 follow-ups

**Follow-up 1 (3–4 days later): new angle, a free and specific insight**
Subject: re: quieter tuesday nights?

Hi [first name], one quick thing I noticed: [your Google Business Profile has no photos of the dining room or menu / searching "[cuisine] near me" in [neighborhood] doesn't show you in the top 3]. That's often a 20-minute fix that brings in walk-ins. Want me to send the steps?

[Your name]

**Follow-up 2 (about a week later): new angle, social proof plus an easy way out**
Subject: last one from me

Hi [first name], I'll leave it here. If more weeknight bookings ever becomes a priority, here's what worked for [similar restaurant]: [one sentence result]. Happy to share how we did it whenever it's useful. Otherwise, all the best with [Restaurant].

[Your name]

## Sender checklist
These can't be seen from the email text, so check them yourself:

- ☐ **SPF** record set for your sending domain
- ☐ **DKIM** signing enabled
- ☐ **DMARC** policy published (start with `p=none` and monitor)
- ☐ **Warmed mailbox**: build up gradually over 2–4 weeks before sending cold email, and ideally use a secondary domain so your main domain's reputation is protected
- ☐ **Volume per mailbox** kept modest, roughly 30–50 cold emails a day
- ☐ **Opt-out line** in every email, and honor it straight away
- ☐ **No link shorteners**. If you track clicks, use a custom tracking domain. Better still, send no links in the first email.
- ☐ **Real identity**: a person's name, company name and physical address in the signature
- ☐ **Test before sending**: run the email through a spam checker (e.g. mail-tester.com) and send to a seed inbox to confirm it lands in the main inbox
