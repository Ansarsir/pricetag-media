# The Price Tag: production repo

Media and production setup for the YouTube channel **The Price Tag** (@thepricetagmoney):
"The money behind everyday things", animated explainers for US earners aged 22–35.

## Layout
- `videos/`: finished episodes and Shorts, pulled by YouTube Studio during upload.
- `production/scripts/`: pipeline (narration, characters, animation build, music and sound effects).
- `production/epNN/`: each episode's script beats and HyperFrames composition.

## Pipeline (per episode)
1. Research topic + 1–2 real news stories; write script beats (`script.py`: list of (narration, visual)).
2. Narration: Kokoro TTS (voice `af_heart`), model files from github.com/thewh1teagle/kokoro-onnx releases (`tts_v1.py`).
3. Characters: Open Peeps (CC0), converted to SVG by text processing (`peeps.py`), source github.com/opeepsfun/open-peeps.
4. Animation: HTML + GSAP composition rendered with HyperFrames (Apache-2.0) (`build_ep1.py`, `ep1.css`).
5. Music and SFX: synthesized originals with mood sections (`score.py`).
6. Render with `npx hyperframes render`, push MP4 to `videos/`, upload via YouTube Studio.

## Editorial rules for every video
1. Real news hook: 1–2 recent, real stories from reputable outlets, named in the video and linked in the description, summarized in our own words.
2. Opinions and takes are welcome, backed by the facts shown.
3. Human moments are told through Maya, a clearly fictional cartoon character.
4. No false claims: never invent personal experiences for the owner, never claim a location. Channel stays location-neutral; no India angle.
5. Sources on screen and in the description for every number.
6. Variety: different story setups and structures each week; no near-identical templates.
7. Owner input is optional; if sent, it becomes the episode's strongest line.
8. Affiliate links: Amazon Associates US tracking ID `thepricetag-20`. Each long episode's description gets a "Recommended reads (affiliate links)" section with 1–2 genuinely relevant books or products (Amazon search links with `&tag=thepricetag-20`, or product links with the tag), followed by the exact line "As an Amazon Associate I earn from qualifying purchases." Never click our own links or buy through them.
10. Own product: the Credit Card Debt Payoff Tracker ($7, Excel / Google Sheets) is at https://thepricetag.gumroad.com/l/ldzosq. Every long episode about debt, credit cards, credit scores, interest or budgeting gets this line right after the opening paragraph of the description: "Paying off card debt? Our Credit Card Debt Payoff Tracker (Excel / Google Sheets) shows your debt-free date and the interest you save: https://thepricetag.gumroad.com/l/ldzosq (our own product)". Shorts on those topics get the same line just above the "For education only" disclaimer. Every long episode ends with a product call-to-action, about 8-10 seconds, placed after the last tip and before the sign-off:
   - Narration (one or two short sentences, reworded each week so it never sounds copy-pasted), e.g. "If you're paying off a card right now, we made a simple tracker that shows your debt-free date and how much interest you'll save. It's linked in the description."
   - Visual: the product cover (products/debt_tracker_cover.png) slides in with a character pointing at it and a pill that says "Link in the description"; the music drops to the bright mood.
   - If the topic isn't about debt or credit, tie it in honestly ("if you've got card debt holding you back...") rather than skip it; never claim the product does something it doesn't.
   - Keep it one CTA: product, then the usual "tell us what you think in the comments" line. No subscribe begging stacked on top.
   - When we add new products, use the one that matches the episode's topic and list it here.
   Shorts don't get a spoken product pitch (no clickable links there); their ending stays "Full video on the channel".
11. Keep-watching hook (every long episode and every Short): in the first 10 seconds, show a sealed "mystery price tag" with a big "?" and say what it hides (e.g. "By the end you'll know the one number your card company hopes you never check"). The tag then sits small in the top-right corner for the whole video and fills up like an hourglass (sand/fill level tied to progress), with a tiny tick or shimmer at each chapter. Reveal the hidden number with a big pop and a sound effect right before the product call-to-action, never earlier. The hidden number must be real, sourced and genuinely interesting. In Shorts, use a 3-second version: "?" tag at the start, reveal in the last 3 seconds.
9. Upload: answer YouTube's AI-use question honestly (AI narration). Not made for kids. "For education only, not financial advice" in every description.
