# Recipes: run media jobs locally or on rented GPUs

Small, copy-paste tools that replace paid APIs for the most common content-team media jobs.

| Recipe | What it does | Where it runs | Tested here? |
|---|---|---|---|
| `rough-cut/rough_cut.py` | Shot list CSV + voiceover → rough-cut MP4 (Ken Burns on stills, loudness -14 LUFS) | Any machine with ffmpeg | ✅ Yes, on generated clips, stills and audio |
| `modal/whisper_captions.py` | Video/audio → `.srt` captions with faster-whisper large-v3 | Modal GPU (T4) | ⚠️ Not run: this build machine can't reach Modal. Test once before relying on it. |
| `modal/tts_kokoro.py` | Read-aloud script → WAV with Kokoro-82M (open weights) | Modal GPU (T4) | ⚠️ Not run (same reason) |

## Rough cut
```bash
# shots.csv
index,duration,file,effect
1,4.5,footage/forest.mp4,
2,3.0,images/kulik_1927.jpg,kenburns
3,3.5,images/map.png,none

python3 rough-cut/rough_cut.py shots.csv voiceover.wav rough_cut.mp4
```
Use the `broll-shotlist` skill to produce the shot list, then this to assemble it. Editors start from
a timed cut instead of a blank timeline.

## Modal (rented GPUs)
1. Each person: `pip install modal && modal setup`. New Modal accounts include a free monthly credit;
   check current amounts at modal.com/pricing.
2. Run a recipe with `modal run <file>.py ...`. You pay only while the GPU is working, and the first run is
   slower because the model downloads (captions cache it in a Modal Volume).

**Estimating cost:** GPU seconds × the GPU's per-second price (T4 is the cheapest tier). Whisper
large-v3 on a T4 typically transcribes faster than real time, and short-form TTS takes seconds per minute of speech.
Time one real episode and multiply. Don't trust anyone's table, this one included, until you've done that.

## Licenses (check before commercial use)
| Model | License | Commercial use |
|---|---|---|
| faster-whisper / Whisper large-v3 | MIT | ✅ |
| Kokoro-82M | Apache-2.0 | ✅ |
| Meta MMS-TTS (has Urdu) | CC-BY-NC 4.0 | ❌ Non-commercial only |
| Coqui XTTS-v2 (voice cloning, many languages) | Coqui Public Model License | ❌ Non-commercial only |

**Urdu voiceover:** the open models that support Urdu well are mostly non-commercial. For monetized channels,
use a commercial TTS with an Urdu voice, or a human voice actor, and use the `voiceover-prep` skill either way.
Check newer open releases. The morning AI Radar briefings flag them when they appear.

## Shorts
```bash
python3 shorts/make_short.py long.mp4 --start 00:03:12.5 --end 00:03:52 --srt long.srt \
  --title "Where is the crater?" --crop blur --out short_01.mp4
```
Cuts a 9:16 Short from a 16:9 video, keeps only the captions inside the clip (re-timed to 0), burns them in,
shows a hook title for the first 3 seconds and normalizes loudness. `--crop center` for centered
subjects, `--crop blur` for wide shots and maps. **Tested** on generated video and subtitles (both crop modes).
Use the `shorts-cutter` skill to pick the moments.
