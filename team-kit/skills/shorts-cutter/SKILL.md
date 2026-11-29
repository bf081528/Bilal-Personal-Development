---
name: shorts-cutter
description: The team's way to cut YouTube Shorts, Reels or TikToks from a long video: picks self-contained 30-60 second moments from subtitles, a transcript or script, with exact timestamps on sentence boundaries, a hook, an on-screen title, crop advice and a ready-to-run cut command. Load this whenever anyone wants Shorts, Reels, clips or vertical videos from a long video, or asks what can be clipped from one.
---

# Shorts Cutter

Shorts from long videos are the cheapest growth a channel has: the research and editing are already
paid for. The skill is in choosing moments that stand alone. A great Short makes sense with no
context and leaves the viewer wanting the full story.

## Inputs
Best: the `.srt` or a transcript with timestamps. Also fine: the script with chapter timings (then
timestamps are estimates, so say so). Ask how many Shorts (default 3) and the target length (default 30-45s).

## What makes a moment work
1. **Self-contained**: understandable without what came before. A name or term that needs setup is a bad start.
2. **Opens on tension**: a question, a surprising fact or a reveal in the first 2 seconds. If the best
   line is in the middle of a passage, the Short can start there and use an on-screen title for the context.
3. **Ends on a payoff or an open loop** that points to the full video ("Full story on the channel").
   Don't end mid-sentence.
4. **Varied**: don't pick three moments from the same chapter.
5. **Original**: these are cuts from the channel's own video, which is fine. Don't suggest re-cutting other creators' footage.

## Output
```
# Shorts plan · <video title> · <n> clips

## Short 1: <working title>
- Clip: <start> → <end> (<seconds>s)   [exact from .srt / estimated from script]
- Hook (first 2s): "<line>"
- On-screen title (first 3s, ≤6 words): "<text>"
- Why it works: one line
- Crop: center (subject in the middle) or blur (wide shots, maps, text on screen)
- Short title (≤60 chars, plus #Shorts) and a 1-2 line description pointing to the full video
- Command:
  python3 recipes/shorts/make_short.py long.mp4 --start <start> --end <end> --srt long.srt --title "<on-screen title>" --crop <mode> --out short_01.mp4
```
Timestamps must fall on sentence boundaries in the subtitles: start at the beginning of a caption
line and end at the end of one. Keep every clip under 60 seconds unless the user asks for longer.
The `make_short.py` recipe is in the Content Team Kit's `recipes/shorts/` folder. If the user doesn't
have it, give an equivalent ffmpeg command instead.
