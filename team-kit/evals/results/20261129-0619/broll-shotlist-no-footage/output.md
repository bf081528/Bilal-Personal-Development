# Shot list · The Dancing Plague of 1518 (cold open) · ~0:14

**Timing basis:** 31 words at about 140 wpm comes to about 13 s of speech. I added roughly 1 s for the pause before the last line, which hits hardest. If the voiceover file has a different length, scale every start time to match.

| # | Time | Narration (first words) | Shot | Type | Search keywords | Source | Dur | License |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:00 | "In 1518, in Strasbourg…" | Slow push-in on a 15th-16th c. woodcut or engraved city view of Strasbourg. A "1518" date card fades in over it. | Public domain archive + original text card | `Strassburg Nuremberg Chronicle 1493`, `Braun Hogenberg Strasbourg 1572`, `Argentoratum woodcut` | Wikimedia Commons; Heidelberg Univ. digital library | 3.5 s | PD (pre-1600 artwork). Date card is original. |
| 2 | 0:03.5 | "…a woman named Frau Troffea…" | Animated map of the Holy Roman Empire and Alsace that zooms to Strasbourg and pins the city, with the name card "Frau Troffea" (no portrait). | Original graphic/animation | `Holy Roman Empire 1500 map`, `Alsace historical map` (base layer) | Built in-house from a PD base map (Wikimedia Commons) or Natural Earth | 3 s | Original. Natural Earth is PD. |
| 3 | 0:06.5 | "…began to dance in the street." | Close shot of feet in rough leather shoes on wet cobblestones, starting to sway and step. Low angle, slightly slowed. | Licensed stock | `feet dancing cobblestones`, `medieval shoes cobblestone`, `barefoot dancing old street` | Pexels / Pixabay. Pond5 or Storyblocks for period-costume options. | 3 s | Pexels/Pixabay license (free, no attribution needed). Check model release. |
| 4 | 0:09.5 | "Within weeks, dozens joined her." | Slow pan across Hendrik Hondius' 1642 engraving after Bruegel, *The Dancing Pilgrims at Molenbeek*: rows of women dragged along as they dance. Ken Burns move from one figure out to the crowd. | Public domain archive | `Hondius Bruegel dancing mania 1642`, `dancing pilgrims Molenbeek`, `choreomania engraving` | Wikimedia Commons; Wellcome Collection | 2.5 s | PD (Wellcome copy: CC BY 4.0, credit "Wellcome Collection"). |
| 5 | 0:12 | (beat) "Some danced until they collapsed." | Tight crop on a single slumped or supported figure in the same Bruegel/Hondius image, desaturated, with a slow zoom that stops dead on "collapsed". Cut to black, or hold, for the next scene. | Public domain archive (re-framed) | as #4, plus `Bruegel epileptic women Molenbeek drawing 1564` | Wikimedia Commons; Albertina, Vienna (original drawing) | 2.5 s + hold | PD |

**Runtime:** about 14 s including a short hold on black after "collapsed".

## Gaps and substitutes
- **No image of Frau Troffea exists.** None was made at the time, so don't use an AI portrait presented as her. Shot #2 uses a name card on a map instead. If you want a person on screen, use a silhouette illustration or an obviously stylised animated figure, and treat it as illustration rather than a likeness.
- **No 1518 image of the Strasbourg outbreak exists.** The Bruegel/Hondius images in shots #4-5 show a different dancing episode: pilgrims at Molenbeek, near Brussels, 1564. They are the standard stand-in, but add a small on-screen caption ("Dancing mania, after Bruegel, 1564/1642") so viewers aren't misled.
- **Period street footage.** Free stock of 16th-century Strasbourg won't exist. Shot #3 works because it shows feet on cobblestones and avoids modern detail. Check each frame for trainers, painted road lines or cars. Fallback: animated woodcut-style feet, or a shadow cast on a wall.
- **"Dozens".** The numbers are disputed. Accounts range from dozens up to about 400 people, and chroniclers likely inflated them. The narration's "dozens" is the safe figure. Don't put a bigger number on screen. Likewise, the line says "collapsed", not "died", so don't add a death-toll graphic. Reports of deaths are poorly sourced.

## Assembly plan (optional)

`shots.csv`
```
index,start,duration,file,effect
1,0.0,3.5,01_strasbourg_woodcut.png,zoompan_in+text_1518
2,3.5,3.0,02_map_strasbourg.mp4,none
3,6.5,3.0,03_feet_cobbles.mp4,slowmo_0.8
4,9.5,2.5,04_hondius_dancers.jpg,pan_left
5,12.0,2.5,05_hondius_crop_collapse.jpg,zoompan_in+desat
```

Turn the stills into clips, normalise everything, then concatenate the clips under the voiceover:
```bash
# still -> clip with a slow push-in (example for shot 1)
ffmpeg -loop 1 -i 01_strasbourg_woodcut.png -vf "scale=3840:-1,zoompan=z='min(zoom+0.0008,1.15)':d=105:s=1920x1080:fps=30,format=yuv420p" -t 3.5 01.mp4

# trim/scale stock clips (example for shot 3)
ffmpeg -i 03_feet_cobbles.mp4 -vf "setpts=1.25*PTS,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30" -t 3.0 -an 03.mp4

# clips.txt: file '01.mp4' / file '02.mp4' / ... then:
ffmpeg -f concat -safe 0 -i clips.txt -i voiceover.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -c:a aac -shortest rough_cut.mp4
```
This only gives a rough cut. The editor still needs to time the "collapsed" zoom-stop to the word, add the caption on the Bruegel image, and do the sound design (for example a faint pipe and drum that drops out on the cut to black).
