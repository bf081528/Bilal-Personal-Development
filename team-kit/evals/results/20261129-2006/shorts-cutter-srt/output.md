# Shorts plan · The Tunguska Event · 2 clips

The full video is only 55 seconds long, so the two clips split it at the natural break: the explosion and the eyewitness (0:00–0:33), then the investigation and the mystery (0:33–0:55). All timestamps come straight from the .srt and fall on caption boundaries.

## Short 1: The Day the Sky Split
- Clip: 00:00:00,000 → 00:00:33,000 (33.0s)   [exact from .srt, captions 1–6]
- Hook (first 2s): "On June 30th, 1908, something exploded over Siberia."
- On-screen title (first 3s, ≤6 words): "80 million trees. No crater."
- Why it works: the opening is a mystery with a huge number in it, and a person who was there makes it real. It ends on a physical payoff, when the shockwave throws him through the air.
- Crop: blur (the opening is probably wide forest shots, maps or text with the area numbers). If the Semenov section shows a single figure, center works there.
- Short title: "The 1908 explosion that flattened 80 million trees #Shorts" (58 chars)
- Description: A blast bigger than London, and no one has ever found a crater. Full story of the Tunguska Event on the channel.
- Command:
  ```
  python3 recipes/shorts/make_short.py long.mp4 --start 00:00:00.000 --end 00:00:33.000 --srt long.srt --title "80 million trees. No crater." --crop blur --out short_01.mp4
  ```

## Short 2: The Trees That Stayed Standing
- Clip: 00:00:33,100 → 00:00:55,000 (21.9s)   [exact from .srt, captions 7–9]
- Hook (first 2s): "It would take nineteen years before a scientist, Leonid Kulik, reached the site."
- On-screen title (first 3s, ≤6 words): "Siberia, 1908: a giant explosion"
- Why it works: it's a puzzle with an answer you don't get. The trees fell in a butterfly pattern but the ones at the center stayed standing, and the line "took another fifty years to find" is a clean open loop that sends viewers to the full video.
- Crop: blur (likely an aerial view or diagram of the butterfly pattern).
- Short title: "Why were the trees at ground zero still standing? #Shorts" (57 chars)
- Description: Scientists took 50 years to solve the Tunguska puzzle. The answer is in the full video on the channel.
- Command:
  ```
  python3 recipes/shorts/make_short.py long.mp4 --start 00:00:33.100 --end 00:00:55.000 --srt long.srt --title "Siberia, 1908: a giant explosion" --crop blur --out short_02.mp4
  ```

### Notes
- **Short 2 is 21.9s, below the usual 30–45s target.** A 55-second source can't fit two separate 30s+ clips that each start cleanly. Starting earlier at 00:00:27,100 would make it 27.9s, but that clip opens on "Then a shockwave threw *him*…", which doesn't make sense on its own. Short is fine for a Short, and a clip that tight often loops well.
- Without the on-screen title, the "It" in Short 2's opening line has nothing to refer to. The title tells viewers what happened, so keep it on screen for the first 3 seconds.
- I haven't looked at the footage, so check the crop choices against the actual shots.

### ffmpeg fallback (if `recipes/shorts/make_short.py` isn't available)
These commands cut the clip, convert it to 1080×1920 with a blurred background and burn in the subtitles. The subtitle timing is shifted to match the clip by first cutting a matching .srt (or by using `-ss` before `-i` with `-copyts` as shown).

```
# Short 1
ffmpeg -ss 00:00:00.000 -to 00:00:33.000 -copyts -i long.mp4 -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];\
[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,subtitles=long.srt,\
drawtext=text='80 million trees. No crater.':fontsize=64:fontcolor=white:borderw=4:x=(w-text_w)/2:y=200:enable='lt(t,3)',setpts=PTS-STARTPTS[v]" \
-map "[v]" -map 0:a -af asetpts=PTS-STARTPTS -c:v libx264 -crf 20 -c:a aac short_01.mp4

# Short 2
ffmpeg -ss 00:00:33.100 -to 00:00:55.000 -copyts -i long.mp4 -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];\
[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,subtitles=long.srt,\
drawtext=text='Siberia, 1908\: a giant explosion':fontsize=64:fontcolor=white:borderw=4:x=(w-text_w)/2:y=200:enable='lt(t-33.1,3)',setpts=PTS-STARTPTS[v]" \
-map "[v]" -map 0:a -af asetpts=PTS-STARTPTS -c:v libx264 -crf 20 -c:a aac short_02.mp4
```
