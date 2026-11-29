# Shorts plan · The Tunguska Event · 2 clips

> **Notes before cutting**
> - Timestamps are **exact** from the subtitles you provided. Every clip starts at the beginning of a caption and ends at the end of one.
> - The whole video is only about 55 seconds long, so two clips that don't overlap can't both reach the usual 30–45 s. Short 1 is 33 s. Short 2 is 21.9 s, which is still a solid length for a Short. I chose not to overlap them so each clip feels new to viewers.
> - `long.mp4` and the Content Team Kit's `make_short.py` recipe were not in the working directory, so ffmpeg commands are given below. Save the subtitles above as `long.srt` next to `long.mp4` first.
> - Crop modes are chosen from the narration (stats, maps and diagrams are likely on screen). Check the footage and switch to `center` if a shot has a single clear subject.

---

## Short 1: The Day the Sky Split
- **Clip:** 00:00:00,000 → 00:00:33,000 (33.0 s)   [exact from .srt, captions 1–6]
- **Hook (first 2s):** "On June 30th, 1908, something exploded over Siberia."
- **On-screen title (first 3s, ≤6 words):** "80 million trees. No crater."
- **Why it works:** It opens with a mystery ("something exploded") and backs it up with huge numbers. Then the eyewitness account adds a human angle and ends on a vivid payoff: a man thrown off his porch.
- **Crop:** blur (the opening stats and the 2,150 km² scale are likely shown with maps or wide aerial shots)
- **Short title:** `A Blast Bigger Than London — and No Crater #Shorts` (50 chars)
- **Description:** In 1908 something flattened 80 million trees in Siberia, and a man in a nearby village was thrown right off his porch. Full story of the Tunguska Event on the channel.
- **Command:**
  ```bash
  # with the kit recipe:
  python3 recipes/shorts/make_short.py long.mp4 --start 00:00:00.000 --end 00:00:33.000 --srt long.srt --title "80 million trees. No crater." --crop blur --out short_01.mp4

  # ffmpeg equivalent (blur-background 9:16, burned captions, title for first 3 s):
  ffmpeg -i long.mp4 -ss 0 -to 33.000 -filter_complex \
  "[0:v]subtitles=long.srt:force_style='FontSize=14,Alignment=2,MarginV=60'[s]; \
   [s]split[a][b]; \
   [a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg]; \
   [b]scale=1080:-2[fg]; \
   [bg][fg]overlay=(W-w)/2:(H-h)/2, \
   drawtext=text='80 million trees. No crater.':fontcolor=white:fontsize=64:box=1:boxcolor=black@0.6:boxborderw=20:x=(w-text_w)/2:y=200:enable='between(t,0,3)'[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k short_01.mp4
  ```

---

## Short 2: The Trees That Stayed Standing
- **Clip:** 00:00:33,100 → 00:00:55,000 (21.9 s)   [exact from .srt, captions 7–9]
- **Hook (first 2s):** "It would take nineteen years before a scientist, Leonid Kulik, reached the site."
- **On-screen title (first 3s, ≤6 words):** "Why were these trees standing?"
- **Why it works:** The title sets up the 1908 blast so the clip makes sense on its own. The middle has a real puzzle: a butterfly pattern of flattened trees with standing trees at the centre. It ends on an open loop ("took another fifty years to find") that sends viewers to the full video.
- **Crop:** blur (the butterfly-pattern map or diagram needs the full frame to read)
- **Short title:** `The Tunguska Mystery Took 50 Years to Solve #Shorts` (51 chars)
- **Description:** At ground zero of the 1908 Siberian blast, the trees were still standing. Here's why it baffled scientists. Answer in the full video on the channel.
- **Command:**
  ```bash
  # with the kit recipe:
  python3 recipes/shorts/make_short.py long.mp4 --start 00:00:33.100 --end 00:00:55.000 --srt long.srt --title "Why were these trees standing?" --crop blur --out short_02.mp4

  # ffmpeg equivalent:
  ffmpeg -i long.mp4 -ss 33.100 -to 55.000 -filter_complex \
  "[0:v]subtitles=long.srt:force_style='FontSize=14,Alignment=2,MarginV=60'[s]; \
   [s]split[a][b]; \
   [a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg]; \
   [b]scale=1080:-2[fg]; \
   [bg][fg]overlay=(W-w)/2:(H-h)/2, \
   drawtext=text='Why were these trees standing?':fontcolor=white:fontsize=64:box=1:boxcolor=black@0.6:boxborderw=20:x=(w-text_w)/2:y=200:enable='between(t,33.1,36.1)'[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 160k short_02.mp4
  ```

---

**About the ffmpeg commands:** `-ss` and `-to` come *after* `-i` on purpose. This keeps the original timestamps inside the filter graph, so the burned-in captions from `long.srt` stay in sync and the title can be timed with the source clock (e.g. 33.1–36.1 s in Short 2). For a `center` crop instead of `blur`, replace everything from `split` to `overlay=...` with `crop=ih*9/16:ih,scale=1080:1920`.
