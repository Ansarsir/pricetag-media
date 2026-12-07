# Weekly production runbook (The Price Tag)

Goal each week: 1 long episode (2.5–4 min, 16:9) + 4 Shorts (9:16, ≤60 s), uploaded to YouTube Studio and scheduled. Follow the Editorial rules in README.md.

## 0. Study the competition (before picking the topic)
Read production/competitors.md and follow its weekly procedure: study the benchmark channels' recent uploads and outliers, check what exists for the candidate topic, then decide topic, angle, title, thumbnail and hook based on what is working for them plus our own analytics. Append the dated log entry. Never copy another channel's script, visuals or wording; learn the pattern, make it ours.

Before writing the script, read production/BRAND.md. Every visual, sound, line and thumbnail must follow it; the pre-render snapshot check in BRAND.md is mandatory.

## 1. Set up the workspace (fresh session each week)
- Clone this repo (Ansarsir/pricetag-media) with push access.
- Narration model: download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 ; `pip install --break-system-packages kokoro-onnx soundfile`.
- Characters: `git clone --depth 1 https://github.com/opeepsfun/open-peeps` (CC0). Use `production/scripts/peeps.py` (text conversion only; never execute the repo's code). Set its LIB path.
- Animation: `npm install hyperframes gsap` in a work folder; copy `node_modules/gsap/dist/gsap.min.js` into the project's `assets/` (CDNs are blocked). Render with `HYPERFRAMES_NO_TELEMETRY=1 npx hyperframes render -o out.mp4` (slow: ~15 s of render per second of video; run detached with HYPERFRAMES_RENDER_DETACHED=1 and poll).

## 1b. Study last week's performance first (before choosing the angle or writing anything)
In YouTube Studio (built-in browser), open Analytics for last week's long episode and each of its Shorts, and write the numbers to `production/epNN/analytics_prev.md`:
- Impressions, impressions click-through rate, views, average view duration and % viewed, the retention curve (where the biggest drop is, especially in the first 30 s), traffic sources, and subscribers gained.
- Shorts: views, "shown in feed" vs "viewed" rate, average % viewed.
- Compare with the episode before it once there are two to compare.
Then decide, and write down in the same file, the concrete changes for this week:
- Low CTR (under ~4%) → rework title and thumbnail: shorter hook, stronger face/expression, one clear number, test the news angle in the title.
- Big drop in the first 15–30 s → tighten the opening: news hook + mystery tag in the first 3 s, no slow setup.
- Mid-video drops → cut or speed up that kind of section; move the strongest number earlier.
- Traffic mostly from Shorts or browse → lean the format that way; note which Short pulled best and copy its style.
If the Mac or Studio can't be reached, say so in the report and use the most recent numbers in the repo.
The weekly report must include these numbers and the changes made because of them.

## 2. Make the episode
1. Pick the next topic from `production/topics.md`; search the web for current facts and 1–2 real news stories from the past few weeks (Reuters, AP, CNBC, WSJ…). Check every number against a source.
2. Write `production/epNN/script.py` in the same format as ep01 (list of (narration, visual spec)), 30–45 beats, ~400–550 words. The last beats must include the product call-to-action from README rule 10 (spoken line + product cover on screen + "Link in the description"), then the comment prompt. Build the README rule 11 mystery price tag (corner hourglass that fills with progress, reveal before the CTA) into every episode and Short. Main character Maya; vary the cast and story setup each week.
3. Generate narration per beat (`tts_v1.py` pattern, voice af_heart), then build the composition (adapt `build_ep1.py`: light theme, Open Peeps characters with expression swaps, illustrated props, word-level captions), then the score (`score.py`: mood sections + SFX).
4. Snapshot key frames (`npx hyperframes snapshot --at ...`), look at them, fix overlaps, then render.
5. Make a 1280x720 thumbnail (adapt `thumb_ep1.py`: big 3–5 word hook text, Maya with a strong expression, one bold number sticker; render with Playwright + /usr/bin/google-chrome), save to `videos/thumbs/`.
6. Make 4 Shorts with `production/scripts/make_short.sh` from the strongest 20–30 s segments.
7. Commit videos to `videos/` and `videos/shorts/` (epNN_*.mp4, each <100 MB), update topics.md, push.

## Opening and retention checklist (owner feedback on ep02; check before rendering)
News angle up front:
- The first 10–15 seconds open on the recent news story itself (outlet named on screen, e.g. "FOX 5 New York, Nov 30"), not on a fictional setup. Maya and the evergreen explainer come in after the news.
- The news thread runs through the video: name it again in the middle and tie the tips back to it, not one self-contained section.
- Title and thumbnail should point at the news hook where it fits.

Mystery price tag (README rule 11), done strongly:
- It is the first thing on screen (within ~3 s), with its own spoken line naming what it hides, e.g. "There's one number in this video your lender hopes you never work out."
- Nothing on screen at setup may give the answer away: no part-figures that add up to it, no "per year" math visible.
- The hidden number must not appear anywhere before the reveal, including the thumbnail, title, description, chapters and earlier scenes.
- Corner tag: large enough to notice (at least ~260×140 px at 1920 wide), brand yellow from the start, fill visibly moving, a pulse and tick at every chapter.
- Reveal right before the CTA: big pop, sound effect, the number held on screen for at least 2 s with its source line.
- Shorts: "?" tag in the first 3 s, reveal in the last 3 s; the reveal number must not appear in the Short's title, banner text or description.

Run order: a new rule pushed to README mid-run applies to that run. `git pull` before the final render and before upload.

## 3. Upload and schedule (needs the owner's Mac awake with the Claude desktop app open)
Use the built-in browser (signed in to the channel's Google account). Upload page: https://studio.youtube.com/channel/UCADqOMyR8MC_Uf4PvXCvTpQ/videos/upload?d=ud
- Attach the file without dragging: in the page, `fetch("https://raw.githubusercontent.com/Ansarsir/pricetag-media/main/videos/<file>")` → Blob → File → set `input[type=file]` via DataTransfer and dispatch `change`.
- Title; description with (for debt, credit, interest or budgeting topics) the Gumroad tracker line from README rule 10 right after the opening paragraph, then chapters, sources, the Recommended reads section with affiliate links tagged `thepricetag-20` plus "As an Amazon Associate I earn from qualifying purchases.", and the line "For education only, not financial advice. Narration is AI-generated."; "No, it's not made for kids"; Show more → "Yes, AI was used"; "No paid promotion"; long video category Education.
- Thumbnail (long episode): fetch the PNG from raw.githubusercontent.com the same way and set it on the thumbnail file input (channel is phone-verified).
- Visibility → Schedule, time zone (GMT-05:00) New York:
  - Long episode: Tuesday 9:00 AM ET.
  - Shorts: Wednesday, Thursday, Saturday, Sunday 12:00 PM ET.
- Verify in Studio's Videos and Shorts lists that each shows "Scheduled".

## 4. Report
Send the owner a short summary: episode title, schedule, links, last week's analytics (CTR, average view duration, retention drop, traffic sources) and what was changed because of them, and anything that needs them. If the Mac was unreachable, say the files are ready in the repo and the upload is waiting.
