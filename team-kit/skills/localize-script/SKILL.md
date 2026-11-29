---
name: localize-script
description: Adapt a finished video script or caption set into another language for a local audience: cultural adaptation, natural spoken phrasing, local references and units, plus a QA report. Use whenever someone wants a script, voiceover, subtitles or YouTube video translated, localized, dubbed or "made for the <language> channel", including Urdu, Hindi, Arabic, Spanish, Portuguese, Indonesian, Turkish and others, even if they only say "translate this".
---

# Localize Script

Literal translation is the most common reason multilingual channels underperform in a second
language. Viewers can tell when a script was written for someone else. The job is to make the
script feel native while keeping every fact intact.

## Process
1. **Read the whole source first.** Note the tone, the hooks, the jokes and idioms, the units, any culturally
   specific references, and the facts that must not change (names, dates, numbers, quotes).
2. **Adapt, don't transliterate.**
   - Rewrite hooks so they land in the target culture. A curiosity gap phrased naturally beats a faithful one.
   - Swap idioms for local equivalents; convert units and currencies (keep the original in brackets when it matters).
   - Replace references the audience won't know with ones they will, *only* where the fact doesn't change.
   - Match spoken register: narration is heard, not read. Use short sentences, and keep it easy to say aloud.
   - Keep `VISUAL:` and `[PAUSE]` cues aligned with the matching lines.
3. **Respect length.** Spoken length should stay within ±10% so the edit still fits. Some languages
   run longer, so tighten rather than letting the video drift.
4. **Run the QA pass** (below) and fix what it finds before returning.

Language-specific notes are in `references/language-notes.md`. Read the section for the target language.

## QA checklist (report it at the end)
- Facts preserved: every number, date, name and quote matches the source
- Natural read-aloud: no sentence a native speaker would trip on
- Hooks adapted: the cold open and re-hooks work in this culture
- Sensitive content: nothing that's offensive or legally risky in the target market
- Length: source words vs target words, estimated minutes

## Output
```
# <Title in target language> · <language> · <est. minutes>

<adapted script with the same section headers, NARRATION / VISUAL / [PAUSE] cues>

## Localization notes
- Changes made (reference swaps, idioms, units) and why
- Lines to double-check with a native speaker
## QA report
<the checklist with ✅ / ⚠️>
```
