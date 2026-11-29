# Cold email QA · Score 24/30

This is already better than most cold emails. It's short, it has no links, it makes a real observation about the restaurant, and it lets her say no easily. Three things hold it back: it gives no proof, the ask is a meeting when it could be something smaller, and the sender details are thin.

| Area | Score | Issue | Fix |
|---|---|---|---|
| Deliverability | 5/5 | About 70 words, no links, no images, no spam-trigger words, plain-text tone. Sender setup can't be checked from the text (see checklist). | Keep it plain text. Don't add a logo signature or links in the first email. |
| Relevance | 5/5 | Strong. Naming the Gulberg branch, the weekend reviews and the quiet Tuesdays on the popular-times chart shows you actually looked. | Check the chart on the day you send. If the branch has several Google listings, make sure you mean the right one. |
| Value | 3/5 | "We help Lahore restaurants fill weekday nights" is a claim with no proof. She can't tell whether it works. | Add one real result, even a small one (e.g. "a DHA café went from X to Y covers on Tuesdays"). Leave out any number you can't back up. Or show value up front by offering a free idea. |
| Ask | 4/5 | "Worth a 10-minute chat next week?" is a yes/no question and it's clear, but a meeting is still a commitment to a stranger. | Offer something cheaper to accept: "Want me to send 2 Reel ideas for a Tuesday-night offer?" Then book the call once she says yes. |
| Subject line | 4/5 | "weekday tables at Café Aylanto" is specific and matches the body, but at 5 words it's at the upper limit. The "é" can display oddly in some email clients. | Try "aylanto tuesdays" or "quiet tuesdays at aylanto". Test it with and without the accent. |
| Compliance | 3/5 | The opt-out line is good and the identity is honest. There's no business address or website, so she can't easily confirm Social Studio is real. If you ever email recipients covered by CAN-SPAM, a physical address is required. | Add a one-line signature: name, Social Studio, street address in Lahore, phone or domain as plain text (not a link). For EU recipients, keep the email this targeted to the business (that's how you justify contacting them under GDPR's "legitimate interest") and honour opt-outs right away. |

**Tone note:** "Tuesday nights look quiet" is fair, but it points at a weakness. Putting the compliment first, as you already do, softens it. Keep that order.

## Rewritten email

**Subject:** quiet tuesdays at aylanto

**Body:**

Hi Sana,

Your Gulberg branch gets great weekend reviews, but Google's popular-times chart shows Tuesday nights are pretty quiet.

We help Lahore restaurants fill weekday nights with short Reels and Google posts. [One real result, e.g. "For a café in DHA, a Tuesday-only Reel offer brought in about X extra tables a week."]

Want me to send over 2 Reel ideas for a Tuesday offer at Aylanto? No call needed. If it's not for you, no worries.

Ali
Social Studio · [street address], Lahore · [phone or socialstudio.pk as plain text]

Reply "stop" and I won't email again.

*(About 85 words. If you have no proven result yet, delete the bracketed line rather than making one up. The free-ideas offer carries the email without it.)*

## 2 follow-ups

**Follow-up 1 (3–4 days later): show value first**

Subject: re: quiet tuesdays at aylanto

Hi Sana, here's one idea to start: a "Tuesday table for two" set menu, filmed as a 15-second Reel in your Gulberg dining room and also posted as a Google offer so it appears when people search for dinner nearby. If you'd like, I can sketch two more like this. Ali

**Follow-up 2 (about a week later): new angle, then close the loop**

Subject: weekday google posts

Hi Sana, one last note. Most restaurants on MM Alam Road haven't added a Google post in months, and the ones that post weekly tend to show up first on Maps for "dinner near me". I'm happy to run a 2-week Tuesday test if you're open to it. If not, I won't follow up again. Ali

## Sender checklist

☐ SPF record set for the sending domain
☐ DKIM signing enabled
☐ DMARC policy published (start at `p=none`, then tighten)
☐ Mailbox warmed for 2–4 weeks before cold sends
☐ Volume kept modest (about 30–50 cold emails a day per mailbox)
☐ Opt-out line in every email, and replies saying "stop" suppressed right away
☐ If you use open or click tracking, set up a custom tracking domain (or turn tracking off for the first email)
☐ Business address and identity in the signature
☐ Popular-times observation re-checked on the day you send
