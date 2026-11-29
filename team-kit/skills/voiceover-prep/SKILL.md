---
name: voiceover-prep
description: Prepare a narration script for text-to-speech or a voice actor (clean read-aloud text, pronunciation guide for names and foreign terms, numbers spelled the way they should be spoken, pauses, emphasis, SSML where supported) and split it into TTS-sized chunks. Use whenever someone is about to record or generate a voiceover, uses ElevenLabs/open-source TTS/voice cloning, gets mispronounced names in AI voice, or asks to make a script "TTS-ready", even if they just paste a script.
---

# Voiceover Prep

Most AI-voice problems are script problems: unspoken symbols, ambiguous numbers, names the model
has never heard. Fix them in the text and every voice, human or TTS, sounds better.

## Steps
1. **Strip non-spoken material**: VISUAL cues, headers, source links, brackets (keep `[PAUSE]` as a pause marker).
2. **Normalize for speech**:
   - Numbers and dates as they should be said: "1908" → "nineteen-oh-eight", "2,150 km²" → "two thousand one hundred fifty square kilometres"
   - Abbreviations expanded (km → kilometres, BCE → B-C-E or "before the common era" per channel style)
   - Symbols spoken or removed (%, &, /)
3. **Pronunciation guide**: list every proper noun, foreign word and technical term with a simple
   respelling (e.g. Göbekli Tepe → "geh-bek-LEE TEH-peh"). Mark the ones TTS commonly gets wrong.
4. **Pacing**: break sentences over ~25 words; mark `[PAUSE]` (≈0.6s) after reveals and `[LONG PAUSE]` (≈1.2s) before chapter turns; mark *emphasis* on one word per key sentence, not more.
5. **Format for the engine** the user names:
   - Plain text with pause markers converted to punctuation ("…" or line breaks) for engines without SSML
   - SSML (`<break time="600ms"/>`, `<emphasis>`, `<phoneme>` or `<sub alias="">`) for engines that support it.
     Say which engines support which tags only if you're sure; otherwise give plain text plus a note.
6. **Chunk**: split into chunks under the engine's limit (default ~2,500 characters), on paragraph or sentence boundaries, numbered for file naming (`vo_01.txt`, `vo_02.txt`...).

## Output
```
# Voiceover script · <title> · <language> · ~<minutes> min
## Pronunciation guide
| Term | Say it as | Note |
## Read-aloud script (chunked)
### Chunk 01 (<chars> chars)
...
## SSML version (if requested)
```
For non-English scripts, apply the same rules in that language (number words, local name pronunciations).
