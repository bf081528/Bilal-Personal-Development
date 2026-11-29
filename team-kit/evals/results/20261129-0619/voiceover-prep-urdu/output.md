# Voiceover script · Mohenjo-daro · Urdu · ~0.2 min (about 12 seconds)

## What changed

| Original | TTS-ready | Why |
|---|---|---|
| `VISUAL: khandarat` | *(removed)* | This is an editor's note, so it shouldn't be read aloud. Put it in the edit timeline instead. |
| `2500 BCE` | **pachchees sau qabl-az-maseeh** | Urdu speakers say years in hundreds ("pachchees sau"). Many TTS engines read "BCE" as English letters. |
| `~4,500` | **lag bhag saarhe chaar hazaar** | Many engines skip "~" or read it as "tilde". "Taqreeban" already appears earlier in the sentence, so "lag bhag" avoids repeating it. |
| `40,000` | **chaalees hazaar** | Some engines read the comma as a pause, or the number in English. |
| `[PAUSE]` | `…` / a line break (plain text), `<break time="600ms"/>` (SSML) | The pause comes after the date reveal, before the next fact. |

## Pronunciation guide

| Term | Say it as | Note |
|---|---|---|
| Mohenjo-daro / موئن جو دڑو | **mo-en-jo-DAA-ro** (Sindhi: *Moen jo Daro*, "mound of the dead") | ⚠️ TTS often gets this wrong. English-trained voices say "mo-HEN-jo DAR-oh" with a flat English "d". The ڑ is retroflex (tongue curled back). In Urdu script, write **موئن جو دڑو**, not a transliteration. |
| qabl-az-maseeh / قبلِ مسیح | **QAB-l az ma-SEEH** | ⚠️ Spell it out in full. The abbreviation "ق م" is often skipped or read letter by letter. |
| abaad / آباد | **aa-BAAD** | Long "aa" at the start. |
| saarhe / ساڑھے | **SAA-rhay** | ⚠️ Retroflex ڑھ. In Roman Urdu, voices tend to say "saar-hee". |
| pachchees / پچیس | **pach-CHEES** | |
| chaalees / چالیس | **CHAA-lees** | |

## Read-aloud script (chunked)

> **Recommendation:** Urdu TTS voices (Azure ur-PK, Google ur-IN/ur-PK, ElevenLabs multilingual and others) pronounce text written in **Urdu script** much more reliably than Roman Urdu. Use the Urdu-script version if you can. The Roman version is for a human voice actor or for reference.

### Chunk 01 · Urdu script (≈110 chars), file `vo_01.txt`

```
موئن جو دڑو تقریباً پچیس سو قبلِ مسیح میں آباد تھا، یعنی لگ بھگ ساڑھے چار ہزار سال پہلے۔ …

یہاں چالیس ہزار لوگ رہتے تھے۔
```

### Chunk 01 · Roman Urdu (≈125 chars), alternative / voice-actor copy

```
Mohenjo-daro taqreeban pachchees sau qabl-az-maseeh mein aabaad tha, yaani lag bhag saarhe chaar hazaar saal pehle. …

Yahan *chaalees hazaar* log rehte thay.
```

Emphasis: *chaalees hazaar* (one emphasis for the key fact).
Visual note for the editor (not spoken): **khandarat (the ruins)**, shown under the first sentence and into the pause.

## SSML version (optional)

Check that your engine supports SSML before you use this. Azure and Google support `<break>`. Support for `<emphasis>` varies by voice, and many neural voices ignore it. If you're unsure, use the plain text above.

```xml
<speak>
  موئن جو دڑو تقریباً پچیس سو قبلِ مسیح میں آباد تھا، یعنی لگ بھگ ساڑھے چار ہزار سال پہلے۔
  <break time="600ms"/>
  یہاں <emphasis level="moderate">چالیس ہزار</emphasis> لوگ رہتے تھے۔
</speak>
```

**Check:** 2500 BCE is about 4,525 years before 2026, so "lag bhag saarhe chaar hazaar saal" is correct.
