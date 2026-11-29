---
name: directory-listing-optimizer
description: Write or improve a local business's page on a directory website (e.g. a restaurant listing) so it ranks in Google and gets cited by AI assistants like ChatGPT, Perplexity and Gemini (AEO/GEO): factual summary, structured facts, FAQ, schema.org JSON-LD, internal links. Use whenever someone is building or improving directory or listing pages, asks about AEO, GEO or "showing up in ChatGPT answers", wants restaurant/business pages optimized, or needs JSON-LD for a LocalBusiness or Restaurant, even if they only paste a business's details.
---

# Directory Listing Optimizer

AI assistants answer "best biryani near Clifton" by quoting pages that state clear, checkable facts
in plain language. Search engines reward the same thing. A good listing page is the most quotable,
most accurate description of that business on the web.

## Inputs
Business name, address, area, cuisine/category, price range, hours, phone/WhatsApp, ordering and
booking links, signature dishes with prices, photos available, reviews (or rating and count),
and anything distinctive (since 1987, family recipe, rooftop, halal, kids' area). Never invent facts.
List anything missing under "Facts to collect".

## Page structure
1. **Answer-first summary (40-60 words)**: who they are, where, what they're known for, price level.
   Write it as a sentence an assistant could quote directly: "Karachi Grill House is a mid-priced BBQ
   restaurant in DHA Phase 6, Karachi, known for chicken tikka and mutton karahi..."
2. **Key facts block**: a definition list or table of cuisine, area, price range (with a currency range),
   hours, ordering options, dietary notes (halal, vegetarian options), parking, family seating.
3. **Signature dishes**: 3-6 items with one honest line each and a price if known.
4. **What people say**: a summary of real review themes (don't fabricate quotes), with rating and count if provided.
5. **FAQ (4-6 questions)** phrased the way people actually ask: "Does X deliver to Y?", "Is X good for
   families?", "What's the price for two at X?". Answer each in 1-2 factual sentences.
6. **Nearby / related**: links to 3-5 related listings or area guides on the same site (internal links).

## Technical
- Title tag (≤60 chars): "<Name>: <Cuisine> in <Area>, <City> | <Site>". Meta description (≤155 chars).
- JSON-LD: `Restaurant` (or the right `LocalBusiness` subtype) with name, address (PostalAddress),
  geo if known, telephone, servesCuisine, priceRange, openingHoursSpecification, url, menu, acceptsReservations,
  and aggregateRating **only** if real rating data was provided. Add `FAQPage` JSON-LD matching the visible FAQ.
- Keep visible text and JSON-LD consistent. Assistants and search engines distrust mismatches.

## Output
The full page copy (with headings), title and meta description, the JSON-LD in one `<script type="application/ld+json">`
block, internal link suggestions, and "Facts to collect" for anything missing.
