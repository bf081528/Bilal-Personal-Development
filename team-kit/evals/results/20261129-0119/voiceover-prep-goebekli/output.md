# Voiceover script · Göbekli Tepe · English · ~0.3 min (about 20 seconds)

## Removed from the read
- `VISUAL: drone shot of pillars.` This is an editor cue. It goes in the edit timeline, not the voice track. It belongs at the end of sentence 2, before the pause.

## Pronunciation guide
| Term | Say it as | Note |
|---|---|---|
| Göbekli Tepe | geh-bek-LEE TEH-peh | ⚠️ TTS often gets this wrong. It may say "GO-beck-lee TEEP". The "ö" is a rounded "uh/eh" sound, like German "ö". |
| Türkiye | TOOR-kee-yeh | ⚠️ TTS may say "TUR-kee" or skip the umlaut. Three syllables. |
| Klaus Schmidt | KLOWSS SHMIT | ⚠️ "Klaus" rhymes with "house". The "d" in Schmidt is silent. |
| Stonehenge | STOHN-henj | Usually fine. |
| B-C-E | bee-see-ee | Spelled out as letters. To use "before the common era" instead, swap it in the script. |

## Normalization applied
| Original | Spoken as |
|---|---|
| c. 9500 BCE | around ninety-five hundred B-C-E |
| SE Türkiye | southeastern Türkiye |
| ~6,000 yrs | some six thousand years |
| 1995-2014 | from nineteen ninety-five to twenty fourteen |
| up to 10 t | up to ten tonnes |

The first sentence was 18 words, so it didn't need splitting. I still split it at "Türkiye" so the comparison with Stonehenge lands as its own beat.

---

## Read-aloud script (chunked)

### Chunk 01 · `vo_01.txt` (339 chars)
Paste this into ElevenLabs as is. The ellipsis gives the pause, and the respellings fix the names.

```
Geh-bek-lee Teh-peh was built around ninety-five hundred B-C-E, in southeastern Toor-kee-yeh. It predates Stonehenge by some *six thousand* years.

Klaus Shmit excavated the site from nineteen ninety-five to twenty fourteen…

Its T-shaped pillars weigh up to ten tonnes.
```

Notes:
- **Remove the asterisks before generating.** They only mark where the emphasis goes (*six thousand*). ElevenLabs doesn't read markdown emphasis. The phrase already falls near the end of its sentence, which is where it gets stressed naturally. To push it further, raise the voice's Style setting.
- The respellings (Geh-bek-lee Teh-peh, Toor-kee-yeh, Shmit) are only for the audio. Keep the correct spellings in any on-screen captions or subtitles.
- `[PAUSE]` (about 0.6 s) became the "…" plus a paragraph break before the final line. That pause is where the drone shot of the pillars goes, so the shot is on screen when "T-shaped pillars" is spoken.

---

## Optional: break-tag version
Some ElevenLabs models accept `<break time="0.6s" />` inline. Support depends on the model and has changed between versions; for example, Eleven v3 uses bracketed audio tags instead of break tags. Test one generation before you commit. If the tag is read aloud or ignored, use the plain version above.

```
Geh-bek-lee Teh-peh was built around ninety-five hundred B-C-E, in southeastern Toor-kee-yeh. It predates Stonehenge by some six thousand years. <break time="0.6s" />
Klaus Shmit excavated the site from nineteen ninety-five to twenty fourteen. <break time="0.6s" />
Its T-shaped pillars weigh up to ten tonnes.
```

For a project with many names, the cleaner long-term fix is an ElevenLabs **pronunciation dictionary** (alias rules: `Göbekli Tepe → Geh-bek-lee Teh-peh`, `Türkiye → Toor-kee-yeh`, `Schmidt → Shmit`). Then the script can keep the real spellings.

---

## Fact check (no changes made)
- About 9500 BCE for the earliest phase is the commonly cited date. Stonehenge is about 3000 BCE, so "about 6,000 years earlier" holds.
- Klaus Schmidt led the excavation from 1995 until his death in 2014. This is correct.
- "Up to 10 tonnes" matches the commonly cited figure for the largest central pillars.
