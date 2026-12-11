# Brief: "The Entire History of the Byzantine Empire" — fully code-drawn animated video (92s, 1920x1080)

You are making a faceless YouTube history video (US audience) as a HyperFrames composition in `index.html`.

**HARD RULE: no raster images and no AI-generated media at all.** Every visual must be drawn by you in code — HTML, CSS, inline SVG, canvas-free vector art, typography. No `<img>`, no image URLs, no stock footage, no external media other than the narration file. This test decides whether code-drawn animation can replace AI image generation for this channel, so make the visuals genuinely good, not placeholder boxes.

## Inputs (local)
- `assets/voice.mp3` — finished narration (Gemini TTS), 92.12 s. Master clock; do not change it.
- `assets/voice.srt` — sentence cues timed to that narration.
- `scenes.json` — 17 beats `{n, start, end, text}`. Each beat's visual must cover `start`→`end` and illustrate what is being said.
- HyperFrames skills are installed in `.claude/skills`. **Start with the `/hyperframes` skill**, let it route you (likely `/faceless-explainer` or `/general-video`), and load `/hyperframes-core`, `/hyperframes-creative`, `/hyperframes-animation`, `/hyperframes-keyframes`, `/motion-graphics`, `/hyperframes-audio` as needed. Follow their rules. Skip any step that generates TTS, music, images or captures a website — narration is final and visuals must be code-drawn. The brief is already confirmed: do not stop to ask questions.

## Visual direction
Illustrated-explainer style (think Kurzgesagt / animated documentary, flat vector with depth), warm Byzantine palette: gold #d4a64a, deep purple #3b1f4a, parchment #efe3c8, ink #1a1220. Serif display face (Cinzel or similar via Google Fonts) + clean sans for captions.

Things to draw in SVG and animate, matched to the narration:
- a gold solidus coin (emperor profile silhouette, rim lettering, shine sweep) — the recurring hero object; the "soldier ← solidus" word morph
- Constantinople skyline / Hagia Sophia silhouette, walls, sea
- a map of the Eastern Mediterranean with the empire's territory expanding and shrinking
- timeline ribbon with dates (312, ~1025, 11th century, 1204, 1453…) sliding past
- data graphics: "72 coins per Roman pound", "~700 years" stability bar, "~90 tonnes of gold" treasury pile, gold purity gauge dropping 87.5% → 33% with count-down, debasement shown as the coin dulling/cracking
- Basil II as a simple silhouetted figure / crown icon
- whatever the later beats need (read scenes.json fully)

Motion: every beat has movement (draw-on strokes, parallax layers, camera push on an SVG group, count-ups, morphs). Smooth transitions between beats (wipes, match-cuts on the coin, cross-dissolves) — no hard black gaps. Vary transitions.

## Also
- One `<audio>` clip for the narration, full length, volume 1. Root `data-duration="92.12"`.
- Burned-in captions from `voice.srt` (bottom-centre, readable, subtle dark backing, exact cue timings).
- Opening hook title over beat 1 (e.g. "The coin that built — and broke — an empire").

## Rules
- Deterministic & seekable: one paused GSAP timeline on `window.__timelines["main"]`; no `setTimeout`, no `Math.random` (use a seeded function if you need noise), no autoplay CSS animations.
- Only local audio + CDN libs (gsap from jsdelivr) + Google Fonts.
- Sub-compositions under `compositions/` are allowed if it keeps things manageable.
- After writing, run `npx hyperframes lint` and `npx hyperframes validate` and fix every error, then run `npx hyperframes snapshot` and look at the frames yourself to fix anything ugly or overlapping. Do NOT render the MP4.

## Lessons from v1 (fix these)
A first code-only version exists at `../ban-D-v1-index.html` for reference. Weaknesses seen in the render:
- Many beats were a coin/figure on a flat purple background — too empty. Every beat needs a full, layered scene (environment, depth, texture, light).
- Characters (Basil II, Constantine, merchants) were stiff flat silhouettes. Give them more illustrated character (faces, costume detail, pose), still vector.
- The Bosporus/Galata map beat (~60-68s) was messy: "Constantinople" label duplicated, a semi-transparent panel covering the map, crude land shapes. Maps must be clean and legible.
- Keep what worked: the coin as hero object, SOLDIER→SOLIDUS morph, gold-purity gauge 87.5%→33%, count-ups, the cracking coin.
