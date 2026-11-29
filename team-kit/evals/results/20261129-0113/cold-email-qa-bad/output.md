# Cold email QA · Score 7/30

**Why nobody replies:** the email probably isn't reaching most inboxes. It has caps, "!!!", "100% guaranteed" and a bit.ly link, and spam filters flag all four. The few people who do see it find nothing about their own restaurant, a vague promise they don't believe, a big ask (a 30-minute call with a stranger) and no name to trust. They delete it.

| Area | Score | Issue | Fix |
|---|---|---|---|
| Deliverability | 1/5 | ALL-CAPS subject, "!!!", "AMAZING OFFER", "100% guaranteed" are classic spam triggers. A **bit.ly shortener** is one of the strongest spam signals, because spammers use them to hide where a link goes. "Click here" adds to it. | Remove the caps, the exclamation marks and the guarantee. Use **no link** in the first email. Write plain text. |
| Relevance | 1/5 | "I came across your company" could be sent to anyone, and the reader can tell. It doesn't say "restaurant" or name anything about them. It reads as a mass send. | Open with one specific, true detail about *their* restaurant, such as their Instagram, their Google reviews or a new menu. |
| Value | 1/5 | "100% guaranteed growth" isn't believable and doesn't say what grows. "SEO, ads, websites, logos and more" looks like a menu, not a solution, and makes you sound like a generalist. | Pick one restaurant problem and outcome, such as full tables on quiet weeknights or more reservations from Instagram. Leave the other services out. |
| Ask | 2/5 | "Book a 30 min call" through a link is a lot to ask of a stranger. | Ask a yes/no question they can answer in 5 seconds. |
| Subject line | 1/5 | "AMAZING OFFER FOR YOUR RESTAURANT!!!" reads as an ad, which is bad for spam filters and for the reader. | 2–5 words, lowercase, specific: e.g. "{restaurant} weeknight covers". |
| Compliance | 1/5 | Signed "Team": no person's name, no company name, no address, no way to opt out. CAN-SPAM requires a physical postal address and an opt-out. Calling a pitch an "offer" in a hype subject also risks counting as a misleading subject. | Sign with a real name and company, add a postal address and a one-line opt-out. For EU/UK recipients, rely on GDPR "legitimate interest": write to business addresses only, keep the pitch relevant to their business, say where you got their address if asked, and honor opt-outs at once. |

## Rewritten email

Fill in the `{placeholders}` with real research for each restaurant. If you can't find one true detail about a restaurant, don't send to it.

**Subject:** {restaurant name} on instagram

**Body:**

Hi {first name},

Saw your {specific dish/post, e.g. "short rib special"} on Instagram. It looks great, but your account hasn't posted since {month}.

We make weekly social content for restaurants, so owners don't have to. {Similar restaurant} in {city} went from {X} to {Y} reservations a month from Instagram after we took it over.

Would it be worth me sending 3 sample posts made for {restaurant name}, free?

Best,
{Your name}
{Agency name} · {Street address, City}
*Not relevant? Reply "no" and I won't email again.*

*(~85 words, no links, one person, one offer, one yes/no ask. Use only results you can prove. If you don't have a case study yet, drop that line instead of making one up.)*

## 2 follow-ups

**Follow-up 1 (3–4 days later, new angle: give something away)**

Subject: re: {restaurant name} on instagram

Hi {first name},

I went ahead and sketched one post idea for you: {one-line concept, e.g. "a 10-second clip of the short rib being plated, captioned 'Thursday only'"}. Posts like that tend to fill quiet nights.

Happy to send two more like it. Interested?

{Your name}

**Follow-up 2 (5–7 days later, new angle: their competitors, then a polite close)**

Subject: {nearby competitor} vs {restaurant name}

Hi {first name},

Quick one: {nearby competitor} posts {X} times a week and is getting {visible signal, e.g. "most of the reviews on Google that mention date night"}.

If more covers from social isn't a priority right now, no problem. Should I close your file?

{Your name}

*(After this, stop. Three emails is enough. A "close your file?" question often gets the most replies, including useful "not now" answers.)*

## Sender checklist

You can't see these in the email text, but they decide whether it reaches the inbox.

☐ **SPF** record set up for the sending domain
☐ **DKIM** signing turned on
☐ **DMARC** record published (start with `p=none`, then tighten)
☐ **Warmed mailbox:** 2–4 weeks of gradual warm-up before cold sending. Use a separate domain (e.g. `getagencyname.com`) so your main domain's reputation isn't at risk.
☐ **Volume per mailbox:** about 30–50 cold emails a day. Spread larger campaigns over several mailboxes.
☐ **Opt-out line** in every email, and opt-outs honored right away
☐ **Physical address and real sender name** in the signature
☐ **Tracking:** turn off open tracking, or use a custom tracking domain. Don't use link shorteners.
☐ **List quality:** verify addresses before sending, and keep bounces under 2%
