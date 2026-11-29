# Shorts plan · The Voynich Manuscript · 2 clips

> **Timestamps are estimates.** No script text or `.srt` was in the folder, so every window below comes from the chapter timings only. Each clip starts on a chapter boundary, because that is the one place a sentence is sure to begin. Before cutting, check each window against the script using the **"Lock the timestamps"** steps at the end. If you paste the script, I can match every clip to exact lines.

Picks are from two different chapters (4:00 drawings, 7:00 failed decodings). These are the two chapters most likely to work for a viewer with no context. The intro and "what we know" depend on setup or give away the ending. "The book's journey" is the backup (see the end).

---

## Short 1: The plants that don't exist
- **Clip:** 4:00 → 4:42 (42s)   [estimated from script chapters]
- **Hook (first 2s):** the chapter's opening line about the drawings. The ideal hook is something like *"This book is full of plants that no botanist has ever been able to identify."* If your script opens the chapter with setup instead, start the clip at the first line that says what is strange about the drawings, and keep the end about 40s after it.
- **On-screen title (first 3s, ≤6 words):** "These plants don't exist"
- **Why it works:** it is pure visuals, it needs no background, and "a plant nobody can identify" is a puzzle the viewer gets in one second.
- **Crop:** blur. The manuscript pages are wide images, and a center crop would cut off the drawings.
- **Short title:** `Nobody can identify these 600-year-old plants #Shorts` (53 chars)
- **Description:** The Voynich Manuscript's drawings have puzzled botanists for a century. Watch the full 12-minute story on the channel.
- **End on:** the last full sentence before the ~4:42 mark. Ideally that is a line like "...and the plants are only the beginning", which leaves an open loop. Don't cut mid-sentence; move the end to the nearest sentence break.
- **Command** (ffmpeg, in case you don't have the Content Team Kit's `make_short.py`):
  ```bash
  ffmpeg -ss 4:00 -to 4:42 -i long.mp4 -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,drawtext=text='These plants don\'t exist':fontsize=72:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=20:x=(w-tw)/2:y=220:enable='lt(t,3)'[v]" -map "[v]" -map 0:a -c:v libx264 -crf 20 -c:a aac -b:a 160k short_01.mp4
  ```
  With the kit:
  ```bash
  python3 recipes/shorts/make_short.py long.mp4 --start 4:00 --end 4:42 --title "These plants don't exist" --crop blur --out short_01.mp4
  ```

---

## Short 2: The codebreakers who lost
- **Clip:** 7:00 → 7:45 (45s)   [estimated from script chapters]
- **Hook (first 2s):** the chapter's opening line about the failed attempts. The ideal hook is the most famous failure, something like *"The man who led the team that broke Japan's Purple cipher spent decades on this book, and got nowhere."* (That is William Friedman, who studied it from the 1940s until his death in 1969.) If he comes later in the chapter, start the clip at that line instead.
- **On-screen title (first 3s, ≤6 words):** "Even the best codebreakers failed"
- **Why it works:** "experts failed" is built-in tension, and it ends on the obvious open question (so what *is* it?), which the full video answers in its last chapter.
- **Crop:** center if this part is mostly talking head or a single portrait. Use blur if it is manuscript pages or text on screen. The command below uses center.
- **Short title:** `The book that beat history's best codebreakers #Shorts` (54 chars)
- **Description:** For over a century, cryptographers have tried to read the Voynich Manuscript, and every attempt has failed. What we actually know is in the full video on the channel.
- **End on:** the end of the first failed attempt (or the first two). Don't run into the next attempt's setup.
- **Command** (ffmpeg):
  ```bash
  ffmpeg -ss 7:00 -to 7:45 -i long.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,drawtext=text='Even the best codebreakers failed':fontsize=64:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=20:x=(w-tw)/2:y=220:enable='lt(t,3)'" -c:v libx264 -crf 20 -c:a aac -b:a 160k short_02.mp4
  ```
  With the kit:
  ```bash
  python3 recipes/shorts/make_short.py long.mp4 --start 7:00 --end 7:45 --title "Even the best codebreakers failed" --crop center --out short_02.mp4
  ```

---

## Lock the timestamps (about 5 minutes)
1. In the script, find the hook line and the closing line for each clip.
2. Count the words from the chapter's first word to each line, then divide by your speaking pace. About 150 words per minute is typical narration, which is roughly 2.5 words per second. Add the result to the chapter start. For example, a hook 50 words into the 4:00 chapter starts at about 4:20.
3. Scrub the video around that time, find the exact pause before the sentence and after the closing sentence, and update `-ss`/`-to`.
4. Keep each clip between 30 and 59 seconds.
5. Better still, export auto-captions as an `.srt` (YouTube Studio → Subtitles → download). Then the times can be exact, and the kit can burn in captions with `--srt long.srt`.

**Backup Short (if one of these doesn't hold up on its own):** 1:30 "The book's journey". It could open on how the book resurfaced in 1912, when the bookseller Wilfrid Voynich bought it, or on the 2009 carbon dating of its vellum to the early 1400s. Use the blur crop for maps and documents.
