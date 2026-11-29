# Voiceover script · Göbekli Tepe · English · ~0.3 min (about 20 seconds)

## Pronunciation guide
| Term | Say it as | Note |
|---|---|---|
| Göbekli Tepe | geh-bek-LEE TEH-peh | ⚠️ TTS often says "GOH-bek-lee TEEP" in an English way. Respell it in the text if the voice gets it wrong. |
| Türkiye | TUR-kee-yeh | ⚠️ Often read as "Turkey" or "TUR-kye". |
| Klaus Schmidt | KLOWSS SHMIT | ⚠️ "Klaus" rhymes with "house". Some voices say "Klawz". |
| Stonehenge | STOHN-henj | Usually read correctly. |
| B-C-E | bee-see-ee | Spelled out with hyphens so it is read as letters. |

## Changes made
- **Removed:** `VISUAL: drone shot of pillars.` This is a cue for the editor and should not be spoken.
- **Kept:** `[PAUSE]` as a pause after the date reveal, turned into a line break and an ellipsis.
- **Written out for speech:**
  - "c. 9500 BCE" → "around ninety-five hundred B-C-E"
  - "SE" → "southeastern"
  - "~6,000 yrs" → "about six thousand years"
  - "1995-2014" → "from nineteen ninety-five to twenty fourteen"
  - "10 t" → "ten tonnes"
- **Emphasis:** one word per key sentence, shown with *italics* here. ElevenLabs doesn't read markdown italics, so the plain-text chunk leaves them out. You can steer stress by retaking a line or by rewording it.

## Read-aloud script (chunked)

### Chunk 01 (319 chars) · `vo_01.txt`
Paste this into ElevenLabs as plain text.

```
Göbekli Tepe was built around ninety-five hundred B-C-E, in southeastern Türkiye. It predates Stonehenge by about six thousand years.

The archaeologist Klaus Schmidt excavated the site from nineteen ninety-five to twenty fourteen...

Its T-shaped pillars weigh up to ten tonnes.
```

The same script with emphasis marked (for review or a human voice actor):
> Göbekli Tepe was built around ninety-five hundred B-C-E, in southeastern Türkiye. It predates Stonehenge by about *six thousand* years.
> The archaeologist Klaus Schmidt excavated the site from nineteen ninety-five to twenty fourteen. [PAUSE ≈0.6s]
> Its T-shaped pillars weigh up to *ten* tonnes.

**If names are mispronounced**, use this phonetic fallback for the first mention:
```
Geh-bek-LEE TEH-peh was built around ninety-five hundred B-C-E, in southeastern TUR-kee-yeh.
```

## SSML version (optional)
This uses only a `<break>` tag. It's commonly used with ElevenLabs' multilingual and Turbo/Flash models, but check what your model supports: the newest expressive models may ignore SSML and use their own audio tags. If a tag is read aloud or ignored, use the plain-text chunk above.

```xml
Göbekli Tepe was built around ninety-five hundred B-C-E, in southeastern Türkiye. It predates Stonehenge by about six thousand years.
The archaeologist Klaus Schmidt excavated the site from nineteen ninety-five to twenty fourteen. <break time="0.6s" />
Its T-shaped pillars weigh up to ten tonnes.
```

Notes:
- `<phoneme>` and `<sub alias>` tags aren't included. Support depends on the model, so the respellings above are the safer fix.
- "The archaeologist … the site" was added so the sentence flows when spoken. Remove it if you need the original wording.
