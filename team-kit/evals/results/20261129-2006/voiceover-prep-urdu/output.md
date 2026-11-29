# Voiceover script · Mohenjo-daro · Urdu · ~0.2 min (~12 sec)

## Changes made
- **Removed** `VISUAL: khandarat`. It is an editor cue, not narration. Keep it in the edit or shot list.
- **`[PAUSE]` kept** after the first sentence (≈0.6s) and turned into punctuation or line breaks in the plain-text versions.
- **Numbers written the way they are spoken in Urdu:**
  - 2500 BCE → *dhaai hazaar qabl-e-maseeh* (ڈھائی ہزار قبل مسیح)
  - ~4,500 → *lag bhag saadhe chaar hazaar*. I used "lag bhag" because the sentence already has "taqreeban", and repeating it sounds odd.
  - 40,000 → *chaalees hazaar* (چالیس ہزار)
- **BCE** → *qabl-e-maseeh*, the usual Urdu narration form. If your channel style uses "B-C-E", swap it in.
- **Emphasis**: one word per key sentence, on *chaalees hazaar*.

## Pronunciation guide
| Term | Say it as | Note |
|---|---|---|
| Mohenjo-daro / موئن جو دڑو | **mo-en-jo DA-ro** (the "d" and "r" are retroflex: ڈ-style "d", ڑ) | ⚠️ **TTS often gets this wrong.** In Roman script it reads the hyphen badly or says an English "Mo-HEN-jo DAH-roh". Urdu script (موئن جو دڑو) gives the most reliable result. |
| qabl-e-maseeh / قبل مسیح | **QABL-e ma-SEEH** | ⚠️ Roman-Urdu TTS may skip the "-e-" (izafat). In Urdu script the engine reads it naturally. |
| saadhe / ساڑھے | **SAA-rhe** (retroflex ṛh) | ⚠️ Roman spelling "saadhe" may come out as a plain "d". |
| dhaai / ڈھائی | **DHAA-ee** | |
| khandarat | n/a | Removed (VISUAL cue). |

## Read-aloud script (chunked)

### Chunk 01 · Urdu script (recommended for Urdu TTS) (~120 chars)
File: `vo_01.txt`
```
موئن جو دڑو تقریباً ڈھائی ہزار قبل مسیح میں آباد تھا، یعنی لگ بھگ ساڑھے چار ہزار سال پہلے۔

یہاں چالیس ہزار لوگ رہتے تھے۔
```

### Chunk 01 · Roman Urdu (use only if the engine/voice expects Latin script) (~140 chars)
File: `vo_01_roman.txt`
```
Mohenjo daro taqreeban dhaai hazaar qabl-e-maseeh mein aabaad tha, yaani lag bhag saadhe chaar hazaar saal pehle...

Yahan chaalees hazaar log rehte thay.
```
*(The "..." and blank line stand in for the [PAUSE]. Dropping the hyphen in "Mohenjo daro" stops some engines from saying "dash" or chopping the word.)*

## SSML version (optional)
Use this only if your engine supports SSML for Urdu (`ur-PK` / `ur-IN`). Support for `<emphasis>` varies a lot between engines and Urdu voices. If tags are read aloud or ignored, use the plain Urdu-script chunk above.
```xml
<speak>
  موئن جو دڑو تقریباً ڈھائی ہزار قبل مسیح میں آباد تھا، یعنی لگ بھگ ساڑھے چار ہزار سال پہلے۔
  <break time="600ms"/>
  یہاں <emphasis level="moderate">چالیس ہزار</emphasis> لوگ رہتے تھے۔
</speak>
```

## Content note
"40,000 log" is the usual upper estimate. Published figures range from about 30,000 to 40,000. If you want the script to stay accurate, consider *"chaalees hazaar tak log"* (یہاں چالیس ہزار تک لوگ رہتے تھے۔).
