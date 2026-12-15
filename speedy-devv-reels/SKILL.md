---
name: speedy-devv-reels
description: Turn one topic line ("how does a wireless mouse work?") into a finished 30-45 s vertical explainer reel (1080x1920 mp4) in a dark 3D cutaway style studied from @speedy_devv's public videos: it picks his closest reference reel and mirrors its shape, finds the facts itself with a source for every fact, offers five openings, writes the script, makes the voice, renders the real object and its cutaway in Blender (a topic with no physical object: ask the person first), scores itself against a 62-item checklist and renders on the laptop. Use it when someone gives a topic line and asks for "a one-line reel", "a reel in that style", "make an explainer about X", or runs this skill.
---

# Speedy Devv style reels

Our recreation of an explainer style, written from studying @speedy_devv's public Instagram videos.
It is not his product, he did not make or endorse it, and it makes no claim to match his. It ships none of his footage, frames, characters, card art, scripts or words.

**One topic line in, one mp4 out.** Ask nothing else unless the line is ambiguous. Ask the person at any step if something is unclear (one question, with options).

## Read first: what the fridge test taught (2026-12-11: it looked "not even ten percent" like his reels)
The fridge reel passed most timing checks and still looked nothing like him. These are now rules, not tips:
1. **Mirror one reference reel.** Before writing anything, pick his closest reel (physical things: `De1g_WXsVJC` trackpad, `DeW3kuNM2v5` touchscreen, `DeZ-ddqMWFE` phone keyboard, `DecOLvTsuFH` battery, `DeY1g0PMFWe` anti-noise) download it into `refs/` (step 0b) and watch it with `STYLE-GUIDE.md` open (the measured style across 17 of his reels). Write `shape.md`: his beats in order with times, what is on screen, the cut type, the sound, the ending. Your reel follows that shape, shortened to 30-45 s, with your topic and your words. Never add a mechanic he doesn't use in that reel.
2. **Dark and calm.** His frames are near-black (#0d0d0d) with dark slate bodies (#181e20) and one lit hero part (his copper; set your own accent). Bright pixels under the captions stay at or under his level (item 62, `scripts/busy.py`; the fridge was 37.6% bright against his 2-13%). Use `kit` materials `slate`, `darkalu`, `blackpaint`; no cream or white interiors filling the frame.
3. **One hero object and one prop** (his finger). No extra props, food, bottles, wisps or decoration. Few parts, big and clear.
4. **No grain or texture** on surfaces (`kit.CLEAN = True`, the default).
5. **End the way the reference ends.** De1g has no end card. Never put a flat 2D card (share sheet, UI) over a 3D reel unless his reference does exactly that. With no card, leave the share ask out of the script, or say it over the object.
6. **Sound like the reference.** De1g has no sound effects and no music: voice only. Set `"sfx": "none"` in `reel.json` when the reference has none.
7. **Cuts like the reference.** De1g cuts hard between cutaway scenes (4 big changes) and fades through black on the laptop open and shut. Don't fly the camera through everything.
8. **Real parts in their real places**, checked from behind, the side and below against real photos (step 5b).
9. **Style frames before the full render.** Render 4 stills with captions and labels at the beats of `shape.md`, put each next to his frame at the same beat (`ffmpeg ... hstack`), look at them, run `busy.py` on them, and fix until they read as his. Only then render every frame.
10. Score with check.py; the 3D items (57-62) count as much as timing. 99.9% on the checklist is not "done" unless the style frames match too.

Paths below are relative to this folder (`speedy-devv-reels/`). `PY` = a Python with numpy and opencv. Plain `python3` is fine for everything else.

## 0. Start the run
- Make `runs/<short-slug>/` and write `run.log` with these lines, then append to it as you go:
  ```
  topic: <the line, exactly>
  fresh session: yes        (yes only if this session started with this request)
  started: <date time>
  ```
- Check the voice tools are up: `curl -s -o /dev/null -w "%{http_code}" ${WHISPER_URL:-http://127.0.0.1:3900}/` must say 200 (a local Whisper server with the OpenAI-style API, used for word timings; set `WHISPER_URL` if yours runs elsewhere). If not, ask the person to start it. The Deepgram key must be in `~/.config/deepgram/key` (never print it).

## 0b. References
- Download the public reels you will learn from (his closest reel for this topic, plus a few more) with yt-dlp: `yt-dlp -o "refs/%(id)s.%(ext)s" <reel link>`. Public reels only, and only to study.
- Transcribe each one into `refs/<id>.txt` (`python3 scripts/words.py refs/<id>.mp4 /tmp/w.json`, then keep the text). These stay on your computer: the score uses them only to make sure your script shares no 6-word run with his.
- Never put his footage, frames, audio or words in your reel.

## 1. Facts: a source for every fact
Search for leads (web search, "standard" first), then **read the page itself** and the part that states the fact.
- **Where, best first:** patents (Google Patents, USPTO, EPO), official docs and developer pages, spec sheets, standards bodies, papers, official announcements, government data. Then the maker's own feature pages. Reputable secondary reporting only when no primary source exists, marked secondary. **Never a source:** forums, social posts, Wikipedia, AI summaries, content farms, another creator's video (they can only point you to a primary source).
- **One fact, one claim**, stated plainly by the source. Your own inference counts only if marked "inference".
- **Numbers** exactly as the source shows them, with units. The hook number and every proof number need a primary source or two independent sources.
- **Changeable facts** (prices, user counts, versions, records): write the read date and "re-check before posting".
- If a fetch summarised a long page, say so, and re-read the exact section when a number depends on it.
- **Confirm every quote word for word.** If your fetch tool only returns summaries, read the raw page: `curl -sL "<url>" | python3 -c "import sys,re,html;print(re.sub(r'\\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',sys.stdin.read()))))" | grep -io "<a few words of the quote>"`. A quote you cannot confirm word for word is not a source: cut the fact (or find another page). PDFs you cannot read are not sources.
- **Say only what the source says.** "US patent 4,306,230 describes X" is sourced; "Company Y invented X" is not, unless a source says that.
- Never put the person's name, email or project into a search.

Write `facts.md` as this table (check.py reads it; keep the columns):
```
| # | Fact | Quote (under 15 words) | URL | Type | Read | Summarised? |
|---|---|---|---|---|---|---|
| 1 | <one claim> | "<exact words, under 15>" | <url> | primary (patent) | 2026-12-11 | no |
| 4 | <inference> | inference from fact 2, marked as one | — | inference | — | — |
```
Write `cut.md`: every fact you dropped (no source, weak source, Wikipedia-only), one line each with why. A fact with no source is cut, never softened.

## 2. Five openings
Write `openings.md`: five numbered lines (`1. ...`), each a **spoken claim** (his most common hook, 11 of 17) or a **number or card on frame 0** (4 of 17), each true per `facts.md`. Then a line `Pick: <n>, because <why>`. If the person is present, let them pick; in a run with nobody to ask, pick and say why.

## 3. Script (30-45 s)
- **100-150 words.** Orion reads about 205 words a minute; the clip adds about 1 s after the voice.
- Shape: follow `shape.md` (his reference beats, shortened): the opening line (**7 words or fewer, so it is said in the first 2 s**), 3-4 "how it works" beats, one part per beat, one proof (a number with a source), then the ending his reference uses.
- **The ask** only if the reference has one: a send to a friend ("Share it with someone who <specific kind of person>."), in your own words.
- Every number and claim comes from `facts.md`. Words are ours: no run of 6 words from any transcript in `refs/`.
- Write `script.txt` (plain spoken text, digits as digits) and `script.md`: a `| Line |` table with **exactly one row holding the whole script** (several rows make the checker count only one), then run:
  ```
  python3 scripts/script_check.py runs/<slug>/script.md refs/*.txt wpm=205 facts=runs/<slug>/facts.md
  ```
- Then check the caption chunks the script will make: `python3 ../../scripts/chunks.py script.txt` (run from the run folder). A caption chunk holds at most 6 words and 38 characters, so a longer clause splits mid-clause; his chunks end at a clause end 71% of the time and item 25 needs 70%. Write mostly clauses of 6 words and 38 characters or fewer, with commas where you would pause. Fix the script until it prints OK.
- Avoid starting two sentences with the same word (scene `at` lookups use a sentence's first word; a repeat needs the `word#2` form). Write a number the way it is said in one token where you can ("2,450" is fine; Whisper may split it, see step 4).
  Fix every overlap. (Its number check flags a number with a trailing full stop, like "1936.", even when facts.md has it: look before you change anything.)

## 4. Voice and word times
From inside `runs/<slug>/`:
```
python3 ../../scripts/voice.py full script.txt voice.wav > voice.log 2>&1
python3 ../../scripts/words.py voice.wav words.json
```
One request for the whole script (voice.py does this). It also writes `voice.mp3`.
- **Pace:** words ÷ voice seconds × 60 must be 200-220. Below 200, voice again 0.1 faster (`python3 ../../scripts/voice.py full script.txt voice.wav speed=1.3 > voice.log 2>&1`, then 1.4, up to 1.5); above 220, 0.1 slower. Changing speed is a normal step, not a hand fix.
- `words.json` must have exactly the script's words. If Whisper splits a number ("2,450" heard as "2" "450") or mishears a word, first re-run words.py with the hard words as a hint: `python3 ../../scripts/words.py voice.wav words.json prompt="Honeywell, ionization"`. If it still mishears, change that word in `script.txt` and voice again. The engine copes with a wrong time on one word (it is re-placed between its neighbours).

## 5. The beat sheet: `reel.json`
The 3D render is the picture (section 5b); `reel.json` lays the overlays on top of it: captions, part labels, picture tags, counters, source card and the send sheet. Every time comes from the voice: `at` is a **word of the script** (`"microphone"`, or `"the#2"` for the 2nd "the" counted from the scene's first word; a capitalised word matches its exact case first). Scenes and their contents land on their word's spoken start.

```json
{
 "topic": "<the line>",
 "script": "<script.txt with one *key* word per caption chunk marked like *this*>",
 "camera_type": "cuts",
 "bg_video": "bg.mp4",
 "object": {"name": "<real object>", "model": "<file>", "licence": "CC0", "author": "<who>", "url": "<where>"},
 "labels": [{"part": "<part>", "text": "<CAPS>", "at": "<word>", "until": "<word>"}],
 "tag": [{"text": "Cutaway illustration", "at": "<word>", "until": "<word>"}],
 "parts": ["<part>"],
 "scenes": [
  {"at": 0, "items": [ {"kind": "big", "at": "one", "text": "1", "under": "<what the number is>"} ],
   "camera": [{"at": "more", "move": "punch"}]},
  {"at": "A", "pill": "How it works", "items": [ ... ]},
  {"at": "It", "pill": "Source", "items": [
      {"kind": "sources", "at": "It", "title": "WHERE THIS COMES FROM", "rows": [
          {"name": "US patent 2,043,416", "note": "Paul Lueg · granted 9 June 1936", "ok": true, "at": "patented"},
          {"name": "Works best on low sounds", "note": "no primary source read", "ok": false, "at": "in"}]},
      {"kind": "counter", "at": "It", "land": "1936.", "from": 1900, "to": 1936, "under": "the year it was patented"} ]},
  {"at": "Share", "items": [ {"kind": "cta", "at": "Share", "title": "Send to", "who": "<short message line>", "names": ["Sam","Priya","Alex","Jo"], "pick": 1, "pick_at": "someone", "send_at": "<last word>"} ]}
 ]
}
```
The 3D keys (`bg_video`, `object`, `labels`, `tag`) are explained at the end of section 5b.

**Overlay kinds** (the engine draws layout, type, colours and timing over the 3D video):
| kind | what it is | keys |
|---|---|---|
| `counter` | rolling number in an outlined box | `at` (roll starts), `land` (the number's word), `from`, `to`, `prefix`, `suffix`, `decimals`, `under` |
| `big` | a big number with no roll | `at`, `text`, `under` |
| `bars` | bar comparison card | `title`, `bars`: [`name`, `value`, `text`, `hot` (orange), `at`] |
| `sources` | source list: tick for sourced, CUT: NO SOURCE for dropped | `title`, `rows`: [`name`, `note`, `ok`, `at`] |
| `cta` | a send sheet (initials, no faces, no app branding) | `title`, `who`, `names`, `pick`, `pick_at`, `send_at` |
A scene can hold a `bars`/`sources`/`cta` card plus a `counter` or `big` under it. `pill` is the small top label (fixed; his step labels never move). `camera`: `punch` (x1.04) on a key word, `pullback` (from 1/0.85 to 1 over 14 frames) on a scene's first word. The camera also drifts slowly through every scene, and new items rise into place (87 px over 9 frames, his card rise).

**Rules for the beat sheet** (the checklist scores these):
- Every scene lasts at least 24 frames (0.8 s) from its word to the next scene's word, so the camera can arrive and hold. The engine stops with a message if not; merge the scenes or move the later one's `at` to a later word.
- One scene per sentence or so; the first scene starts at word 0; the last scene is the `cta`, on the first word of the ask, on screen for the last 1.5 s or more.
- **Every spoken number** gets a `counter` (or `big`) whose `land` is that number's word.
- **Every named part** goes in `parts`, and gets a label in `labels` on its word.
- If the script says where something comes from (patent, source, study, docs), add a `sources` card with the real rows from `facts.md` and at least one cut row from `cut.md`.
- Key words are marked `*word*` in `script`: at most one per caption chunk, a number if there is one, else the word that carries the point. Any chunk of 3+ words you don't star gets one picked by the engine. He leaves about 1 chunk in 6 with no box, when it only links two ideas: put `~` before one word of such a chunk (`~and the rubbing`) to keep it unboxed. Item 26 wants 75-95% of chunks boxed.
- `camera_type`: `"travel"` (the default: all scenes sit in one tall space and the camera pushes down to the next one on its first word, 12 frames, his vertical push) or `"cuts"` (scenes swap on words with a whip or a hard cut; set `in` per scene to `"whip"` or `"cut"`). For 3D reels the camera moves live in the shot list (`shots.py`), and scenes swap with `"cuts"`.

**Topics with no physical object** (a feeling, a price, an idea): this skill builds only real objects in 3D. Ask the person before going on.

## 5b. The real object in 3D (how he shows a thing and breaks it down)
For any topic about a physical thing (a fridge, a trackpad, a battery), the scenes are Blender renders of the real object. His order: the real object as a product shot, then the inside as a cutaway ("Cutaway illustration" tag, bottom left), the camera moving through one space to each part on the word that names it, then a pull back to the whole object.
- **Why his frames look crisp (measured 2026-12-12 on 6 of his frames against 4 of ours, stage y 520-1800).** It is not grain: background noise is the same in both (his 0.14-1.15, ours about 0.5). The differences are:
  1. **Everything is in focus.** Subject sharpness (Laplacian variance) is 43-797 in his frames and 18-115 in ours, which is soft from depth of field. Render with no depth of field.
  2. **Bright edges and panels.** His brightest 5% sits at luma 122-200; ours sat at 58-109. Give the light pale edges on bevels and metal, and light grey panels, so the parts read against the dark.
  3. **Blacks are lifted, not crushed.** His darkest 5% is luma 6-19 (ground about #0d0d0d); ours was 0-1 from the vignette. The vignette may darken toward #0d0d0d but never to pure black.
  4. **The subject fills the stage.** Flat background covers 2-66% of his stage and 80-90% of ours. The object fills the width (see framing).
- **His shot kinds for a physical object (frame sheets of 5 reels, 2026-12-12; see `STYLE-GUIDE.md`).**
  - The whole real product in a real setting, often with a hand.
  - The cutaway, or an x-ray of the parts in place inside the product.
  - A macro of a surface.
  - The real settings screen when there is one.
  - A big number readout.
  - The share sheet at the end.

  Parts keep their real materials. Only the energy glows (signal, light, current, sound): drawn as lines or particles, in your accent colour (his are gold). Never outline a part. Each shot gets a small grey tag at the bottom left in our words (for example "Magnified illustration"). The ground is a real surface such as a dark wood desk in soft light, never an empty void.
- **Free tools only by default.** Build models in Blender. Paid generators (Fal image or image-to-3D) only when the person says yes for that run.
- **Picture tags (his, in 11 of 17 reels and every hardware one).** One small grey tag per shot, left 57 px, top about 1500 px (his: 1410-1618, below the object, one height per reel), set with the `tag` list in reel.json. Use one of four kinds: what the picture is ("Cutaway illustration", "Magnified illustration"), what was changed ("Movement exaggerated", "Slowed down", "Not to scale", "Values illustrative"), invisible energy with its colour ("Radio waves drawn in white, invisible in air"), or a data note. Our own wording.
- **Sound (earshot on his separated tracks, all 17; `STYLE-GUIDE.md`).** For a hardware explainer: one even voice at about -14 LUFS, no music bed with a beat, and at most a faint layer of tiny ticks and taps 20+ dB under the voice on picture changes. Loud effects only in fast-cut reels (5 of 17).
- **No credits.** His descriptions carry no credits and no hashtags (17 of 17), so the reel uses only models that need no credit: CC0 downloads or our own models built in the run. There is no CC0 computer mouse or hand, so the wireless-mouse run builds both.
- **Get a real model first, never hand-model what can be downloaded.** Search Poly Haven (CC0) first. Avoid NC licences and brand logos. Log every download in `LICENSES.md` in this folder; CC-BY models are not used (see No credits above).
- Build only the inside parts no free model has (compressor, coils, pipes), sized from real photos and the real model's measured size (`kit.append_glb` prints it). Example: `examples/fridge-3d/fridge.py`.
- Shot list: `runs/<run>/shots.py` (start from `examples/fridge-3d/shots.py`, but its look is the failed one: replace its cream materials with slate, drop its food, wisps and fly-through): camera keys on word frames from `manifest.json`, one shot per beat of `shape.md`, hard cuts where he cuts (jump the camera keys on one frame), the part that does the work lit in orange on its word, the prop (finger) acting on the object. Test stills first: `shots.py -- <run> test 10,40,...`, then `final`. Time: about 7 s a frame at 1080x1920 on the M4, so 30-45 s is 2-3 hours: run it in the background, and frames already rendered are kept.
- Before the full render, render the model from behind, the side and low behind, and compare with real photos: every part where it is on the real object (fridge: grille flat on the back, compressor in a steel-lined compartment at the bottom back, evaporator behind the freezer's back panel). Slice everything except the working parts on the cutaway plane, so nothing pokes out or lies loose.
- **The bar for every 3D model render: 99.9% on both rulers, plus an eye check**. Score with `PY ../../scripts/rulers.py ref.jpg cmp.jpg y0 y1 ours.png` (the plain ruler: a pixel fails if its brightness is off by 24 or more, a 2 px shift allowed; dark-strict: where the reference is darker than 60, a pixel needs to be within 8). Report both numbers and look at the side-by-side it writes. A yes on a preview is not the bar. Match by eye first, then push the score as high as it honestly goes; never lift it with tone or glass patches. Measure before fixing. Work in batches by shot family, not one shot at a time. Only work at this bar goes into the skill.
- **What the render is measured against.** Mirroring one of his shots: his frames, read as numbers only (never his pixels in our work; comparisons stay in scratch). An object his reels don't show: real reference pictures of the real object and its parts, found with web search, measured the same way, kept in scratch, never put in the reel. CC0 pictures may be downloaded (list them in `LICENSES.md`); any other licence is measured only.
- A camera hold must last 0.6 s or more after it lands, or the part's label cannot be read (check item 58).
- `reel.json` for 3D: `"bg_video": "bg.mp4"`, `"object"` (name, model, licence, author, url), `"labels"` (part, text in caps, at, until), `"tag"`. Labels follow the part on every frame from `anchors.json`. `make.py` encodes `bg/` itself.

## 6. Description
`description.md`: a question or claim line, one line on how it works, a source credit line (plain text). **No hashtags** (his 17 of 17 have none).

## 7. Build, render, score, fix
From `runs/<slug>/`:
```
python3 ../../scripts/whip.py .                # 3D reels: his whips into and out of the desk shots (shots.py writes whips.json)
python3 ../../scripts/vignette.py .            # 3D reels: his dark frame edges (item 31), once per frame
python3 ../../scripts/make.py .                 # build + HyperFrames render + voice and effects mix -> reel.mp4
PY ../../scripts/check.py .                       # 62-item score -> score.md, score.json
```
- Run `PY ../../scripts/busy.py reel.mp4 ../../refs/<reference>.mp4` if item 62 fails, and darken: slate materials, less light, fewer bright parts.
- Look at the result: `ffmpeg -i reel.mp4 -vf "fps=3,scale=216:384,tile=10x5" -frames:v 1 sheet.jpg`, then read `sheet.jpg`. Write your by-eye calls for items 34, 35 and 41 in `eye.json` (`{"34": "PASS", "35": "PASS", "41": "PASS"}`), only when they are true.
- **Compare with his guide, not one reel**. The yardstick is `STYLE-GUIDE.md` (all 17 reels) and the measured ranges in `formula.json` and `checklist.md`. Look at our frames next to frames from several of his reels, not only the closest one. A difference counts as a gap only when the guide shows it in several of his reels. A detail seen in one reel is an option, and gets tagged "one reel". Anything the guide has not measured yet gets tagged "not in the guide" and is checked across the 17 before it becomes a rule.
- Pacing (items 46-48): if they fail, change the shot list (shorter holds, a camera move or cut on a word), then render again.
- Fix what else failed (most fixes are in `reel.json` or the script), render and score again. Append each round's score line to `run.log`. Write `hand fixes: <n>` in `run.log` (count changes you made to the engine or by hand outside this skill's steps; changes to `reel.json` are normal steps).
- Sound follows the reference (rule 6). Where his reference has effects, they are automatic: a few of our own synth hits on proof words (counter landing, labels, send), none under the opening line, at most one every 2 s, no music bed, loudness -14 LUFS.

## 8. Deliver
`runs/<slug>/reel.mp4` (never a wav) and `score.md`. Tell the person: the score, what failed, what is untested, and every fact that needs a re-check before posting. Never post or publish it.

## Limits (say these plainly)
- Needs the internet while rendering (Google Fonts, GSAP from a CDN), Deepgram for the voice (a few cents) and a local Whisper server for word times.
- The counter is one text run that rolls on an eased curve; his has separate digit slots. Captions, sizes and timings are measured from his frames (`formula.json`); scene layouts follow his zones by eye.
- Rendering a 30-45 s 3D reel takes 2-3 hours on the M4.
