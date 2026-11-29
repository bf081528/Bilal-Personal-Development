---
name: channel-health-report
description: The team's weekly check across one or many YouTube channels: policy status first (strikes, YPP reviews, limited ads), then each channel against its own baseline (views, watch time, CTR, retention, RPM, cadence), cross-channel patterns, and concrete actions with owners. Load this instead of eyeballing numbers whenever anyone shares channel stats or YouTube Studio exports, asks how the channels are doing, which channel is in trouble, or why views or revenue dropped.
---

# Channel Health Report

When a team runs many channels, problems hide in the averages. The report answers one question:
**which channels need action this week, and what action?**

## Inputs
Per channel: name/language, status (monetized, limited, under review), last 7 and 28 days of views,
watch hours, CTR, average view duration, RPM/revenue, uploads, subscribers, plus any policy emails,
limited-ads icons, copyright claims or strikes. CSV exports from YouTube Studio or pasted text both work.
Missing fields are fine. Report them as missing and don't guess.

## Analyse
1. **Status first**: any strike, YPP review, or policy warning goes to the top, regardless of performance.
2. **Trend vs. own baseline**: compare each channel with its own 28-day average, not with other channels.
   Flag drops over 20% in views or watch time, CTR under the channel's norm, and retention drops.
3. **Revenue quality**: RPM changes and the share of videos with limited ads.
4. **Cadence**: uploads vs the channel's normal rhythm (a drop often explains a views dip).
5. **Pattern check across channels**: the same problem in many channels usually means one cause (a
   template, a voice, a topic type). Name it.

## Output
```
# Channel health · week of <date> · <n> channels

## 🔴 Act this week
| Channel | Issue | Evidence | Action | Owner |
## 🟡 Watch
## 🟢 Healthy (one line each)
## Cross-channel pattern
## Missing data
```
Every action needs an owner. If the user hasn't named people, name the role that should own it
(channel manager, upload manager, content lead, scriptwriter, editor) so the report can be acted on
as soon as it's read. Never leave the owner blank or "TBD".

Actions must be concrete ("retitle the 3 videos with limited ads; run yt-policy-precheck on the next
5 uploads"), never "monitor the situation". For policy issues, recommend fixes that bring content
in line with YouTube's policies and the appeal path where appropriate. Don't recommend ways to avoid detection.
