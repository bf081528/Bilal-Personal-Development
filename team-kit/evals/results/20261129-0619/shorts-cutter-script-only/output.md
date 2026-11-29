# Shorts plan · The Voynich Manuscript · 2 clips

> **Read this first: every timestamp below is an estimate.** I worked from the chapter timings only (0:00 intro · 1:30 the book's journey · 4:00 the strange drawings · 7:00 failed decodings · 10:00 what we know). The script itself wasn't attached; this folder had no script, `.srt` or video file. So:
> - Each clip gives an **estimated in/out point** and a **search window**. Find the hook line in your script or timeline, start on the first word of that sentence, and end at the end of the payoff sentence.
> - The hook and payoff lines are **drafts based on well-documented Voynich facts**. Swap in your script's own wording so the audio matches. If your narration doesn't cover a fact I've used, pick the nearest equivalent line.
> - If you send the script or an `.srt`, I can lock exact sentence-boundary timestamps.

The two clips come from different chapters, so they don't overlap and each one teases a different part of the full video. I left out the intro, which needs to stand alone, and the "what we know" chapter, which works better as the reward for watching the full video.

---

## Short 1: The Plants That Don't Exist
- **Chapter:** 4:00 the strange drawings
- **Clip:** ~4:15 → ~4:55 (≈40s) *[estimated from chapter timings; search window 4:00–5:30]*
- **Hook (first 2s):** "More than a hundred plants are drawn in this book, and botanists can't confidently identify almost any of them."
- **Payoff / end line:** close on the open question, along the lines of "So are these real plants, drawn badly, or something nobody's ever seen?" End on that full sentence, then a 1s hold on the manuscript page.
- **On-screen title (first 3s, ≤6 words):** "These plants don't exist"
- **Why it works:** A visual mystery that needs no context. Viewers don't need to know what the Voynich is to be hooked by impossible plants, and the manuscript pages carry the Short visually.
- **Crop:** **blur**. The manuscript pages are wide images, and a center crop would cut off the drawings.
- **Short title:** `Nobody Can Identify These 600-Year-Old Plants #Shorts` (53 chars)
- **Description:** A 15th-century book full of plants no botanist can name, written in a script no one can read. The full story of the Voynich Manuscript is on the channel.
- **Command** (ffmpeg, because the `make_short.py` recipe isn't in this folder):
  ```bash
  ffmpeg -ss 00:04:15 -to 00:04:55 -i long.mp4 -filter_complex \
  "[0:v]split=2[bg][fg]; \
   [bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bgb]; \
   [fg]scale=1080:-2[fgs]; \
   [bgb][fgs]overlay=(W-w)/2:(H-h)/2, \
   drawtext=text='These plants don’t exist':fontcolor=white:fontsize=72:borderw=4:x=(w-text_w)/2:y=220:enable='lt(t,3)'[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k -movflags +faststart short_01.mp4
  ```
  If you have the Content Team Kit recipe:
  `python3 recipes/shorts/make_short.py long.mp4 --start 4:15 --end 4:55 --title "These plants don't exist" --crop blur --out short_01.mp4`. Add `--srt long.srt` once you have subtitles.

---

## Short 2: The Man Who "Cracked" It
- **Chapter:** 7:00 failed decodings
- **Clip:** ~7:20 → ~8:05 (≈45s) *[estimated from chapter timings; search window 7:00–8:30]*
- **Hook (first 2s):** "In 1921, a professor announced he'd finally decoded the Voynich Manuscript, and for a while people believed him."
  *(This is William Newbold's Roger Bacon theory, which John Manly took apart in 1931. If your script leads with a different failed decoding, such as the WWII codebreakers or the 2019 "proto-Romance" claim, use that one. The structure is the same: confident claim, then collapse.)*
- **Payoff / end line:** the debunk, along the lines of "The 'hidden letters' he found were just cracks in the ink." Then end on an open loop: "He wasn't the last to get it wrong." Stop at the end of that sentence.
- **On-screen title (first 3s, ≤6 words):** "He 'solved' it. He hadn't."
- **Why it works:** A complete mini-story with a setup, a twist and a punchline in under a minute. The final line opens a loop that points to the full video's other failed attempts.
- **Crop:** **center** if this section is mostly narrator or archival portrait shots. Switch to **blur** if it's mostly manuscript close-ups or on-screen text.
- **Short title:** `He Claimed He Decoded the Voynich Manuscript #Shorts` (52 chars)
- **Description:** He said he'd decoded the world's most mysterious book, and people believed him. Watch the full video on the channel for every failed attempt and what we actually know.
- **Command** (ffmpeg, center crop):
  ```bash
  ffmpeg -ss 00:07:20 -to 00:08:05 -i long.mp4 -vf \
  "crop=ih*9/16:ih,scale=1080:1920, \
   drawtext=text='He “solved” it. He hadn’t.':fontcolor=white:fontsize=72:borderw=4:x=(w-text_w)/2:y=220:enable='lt(t,3)'" \
  -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k -movflags +faststart short_02.mp4
  ```
  Recipe version:
  `python3 recipes/shorts/make_short.py long.mp4 --start 7:20 --end 8:05 --title "He 'solved' it. He hadn't." --crop center --out short_02.mp4`

---

## Before you publish
1. **Lock the timestamps.** Scrub to each search window, find the hook sentence, and set the in point on its first word. Set the out point after the last word of the payoff sentence, with about 0.3s of tail so it doesn't clip. Keep both Shorts under 60s.
2. **Check the facts against your script.** The dates and names above are well documented, but your narration should match your own script word for word.
3. **Captions:** Shorts without burned-in captions perform worse. If you don't have an `.srt`, generate one with YouTube's auto-captions or Whisper. You can burn it in with the recipe's `--srt` flag or with ffmpeg's `subtitles=long.srt` filter. If you trim a clip, shift the captions to match it.
4. **drawtext note:** if your ffmpeg build complains about fonts, add `fontfile=/path/to/font.ttf` to the `drawtext` options. You can also drop `drawtext` and add the title in your editor.
5. **Optional third Short:** if you want one more later, the **1:30 book's journey** chapter has a good stand-alone hook. A bookseller finds a strange manuscript in an Italian villa in 1912, and carbon dating later places its vellum in the early 1400s.
