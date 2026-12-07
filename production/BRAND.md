# The Price Tag - brand bible (every long video, Short and thumbnail must follow this)

Goal: someone scrolling should recognise a Price Tag video in 2 seconds, with the sound off, before reading the channel name. Nothing should look like a default template or "generic AI explainer".

## 1. The world: everything is a receipt
- Background is warm receipt paper (#F6F1E7) with faint paper grain, never flat white or gradient tech backgrounds.
- Scene transitions are a receipt printing out / tearing off (with a short thermal-printer sound). No generic swipes, zooms or glitch transitions.
- Numbers always appear in receipt-style monospace type, printed line by line, with a running TOTAL at the bottom where it fits.
- Sources on screen appear as a small "RECEIPT" slip in the corner (outlet + date), not plain caption text.

## 2. The mascot: TAG
- An original character: a yellow price tag (#FFC400) with a string loop, two dot eyes and an expressive eyebrow line. Drawn by us in code (SVG), never a stock or known character.
- TAG is the narrator's sidekick: it appears in the cold open, reacts to shocking numbers (eyebrow up, spins, sweats), and does the final reveal.
- TAG replaces the old generic "mystery price tag": the hourglass is TAG slowly filling with yellow from the bottom as the video progresses.
- Maya and the Open Peeps cast stay as the humans in the story, but dressed in the brand palette (ink black, tag yellow, receipt red accents) so they don't look like default Peeps.

## 3. Signature lines (say them every episode, same words)
- Open: "Everything has a price tag. Today we find the real one." (after the news hook, within the first 15 seconds)
- Reveal: "The real price of [thing] is..." then TAG flips over to show the number, with a cash-register sting.
- Close: "Check the receipt." (pointing to sources in the description) before the CTA.

## 4. Sound identity
- 2-second sonic logo at the start and end: receipt printer chatter + single register "ding". Same file every time (production/assets/sonic_logo.wav; create once if missing, then reuse).
- Mood music stays, but always keep the same sound effects set: printer, ding, paper tear, stamp thud. No generic whooshes.

## 5. Palette and type (strict)
- Ink black #141A2A, receipt paper #F6F1E7, tag yellow #FFC400, receipt red #D64545 (bad numbers), money green #2E9E6B (good numbers). Nothing else except greys.
- Headlines: one heavy condensed sans (e.g. Anton or Bebas Neue, bundled locally). Numbers: a monospace receipt font (e.g. IBM Plex Mono). Body: the same sans throughout. Never system default fonts.
- Lines have a slight hand-drawn wobble ("line boil", 2px, 8fps) so it reads as crafted, not vector-perfect.

## 6. Thumbnails (one system, always)
- Receipt-paper background, ONE big object or person on the left, TAG on the right holding the key number in red or green, max 3 words of text in the heavy condensed font.
- Same layout every time so the channel grid looks like a set.

## 7. Voice and personality
- Opinionated and a little cheeky ("your bank would rather you didn't watch this"), never neutral textbook tone.
- Every script has at least one joke and one moment where TAG reacts.
- Plain words, short sentences, US audience, no India angle, no claimed personal experiences.

## 8. Things that make it look generic (banned)
- Flat white or purple/blue gradient backgrounds, default fonts, stock icon packs, emoji as graphics, "AI glow" effects, random floating particles, identical card-slide layouts scene after scene, generic whoosh transitions.

## Before rendering
Snapshot 4 frames (cold open, a number reveal, a story scene, the final reveal) and check each one against sections 1-8. Fix anything that could belong to any other channel.

## Reference implementation
production/brand_preview/ holds the approved-style preview: page.py (TAG SVG rig with hourglass fill, blink, brows, flip reveal, audio-driven lip-sync from mouth.json, receipt print-in with steps(), line boil filters, paper grain), build.py (VO placement, synthesized printer/ding/thud/tear/pop SFX, ducked pluck bed, lip-sync envelope) and thumb_template.html (thumbnail system). Reuse these components instead of redrawing.
