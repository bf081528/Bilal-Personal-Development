---
name: broll-shotlist
description: The team's footage plan for a narration script: a timed shot list (shot, type, search keywords, source, duration, license), gaps flagged with substitutes such as maps or animation, and an optional ffmpeg rough-cut plan. Load this instead of listing visuals freehand whenever anyone has a script and asks what footage, visuals or B-roll they need, wants a shot list or edit plan, or wants to speed up or automate a rough cut.
---

# B-roll Shot List

Editors lose most of their time searching for footage. A good shot list front-loads that: every
narration line maps to a findable visual with a duration, so the rough cut becomes assembly.

## Process
1. **Time the script.** Narration runs at about 140 words per minute (adjust if the user gives a voiceover
   file length). Estimate the start time and duration of every line or `VISUAL:` cue.
2. **Pick a shot per beat.** Change the visual every 3-6 seconds for retention, and hold longer on
   reveals. Prefer, in this order: original graphics/maps/animation, public domain archive, licensed stock, AI-generated.
   Original visuals also make the video more clearly original for monetization.
3. **Make it findable.** For each shot give 2-3 search keywords and a suggested source (e.g.
   Wikimedia Commons, Library of Congress, NASA, Pexels/Pixabay, the channel's stock library).
4. **Flag the gaps**: beats where no legal footage is likely. Suggest a map, text card, diagram or animation instead.

## Output
```
# Shot list · <title> · <est. runtime>

| # | Time | Narration (first words) | Shot | Type | Search keywords | Source | Dur | License |
|---|---|---|---|---|---|---|---|---|

## Gaps and substitutes
## Assembly plan (optional)
```
If the user wants automation, add an **assembly plan**: a CSV (`index,start,duration,file,effect`) and an
ffmpeg concat approach that turns downloaded clips plus the voiceover into a rough cut, e.g.:
```bash
# each clip trimmed/scaled to 1920x1080 and its duration, then concatenated under the voiceover
ffmpeg -f concat -safe 0 -i clips.txt -i voiceover.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -c:a aac -shortest rough_cut.mp4
```
Explain that the editor still polishes: pacing, zooms, sound design. The plan is meant to remove the searching, not the editing.
