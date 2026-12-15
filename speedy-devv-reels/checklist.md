# One-line reel: the checklist (draft for 2026-12-11)

Every item is pass or fail, with the number it is measured against. Score = items passed ÷ items that apply. 99.9% means every item passes. Numbers come from his 17 reels (cross-reel pass 2026-12-11) and our measured recreation (`recreation/progress.md`, `capgen.py`, `view-counter-opening/formula.json`). How each is checked: **script** (a check runs on the render or the files) or **eye** (looked at, and marked as such in the report).

Open points settled by 2026-12-11: CTA send-to-a-friend, no music bed, captions 4 frames early, his pacing numbers, sparse effects on words.

## A. Facts and words (10 items, sources per handoff §5b)
1. Every number and claim in the script is in `facts.md` with a URL, a quote under 15 words, source type (primary/secondary), date read, and whether the page was summarised. **script** (`script_check.py ... facts=facts.md`, plus a field check on `facts.md`)
2. Each fact comes from the primary source (patent, official docs, spec sheet, standard, paper), or is marked secondary with the reason. Forums, social posts, AI summaries and other creators' videos are never the source. **script** (source type present) + **eye** (domain fits the type)
3. The hook number and every proof number have two independent sources, or one primary source. **script**
4. No secondary-only fact is said as certain. **script** (secondary facts flagged) + **eye** (wording)
5. Facts that change (prices, user counts, versions, records) carry their read date and a re-check flag. **script**
6. `cut.md` exists and lists every fact cut for no source or a weak one, with why. **script**
7. No quote in `facts.md` or `cut.md` is 15 words or longer. **script**
8. No run of 6 or more words from any of his 17 transcripts. **script** (`script_check.py`)
9. Five openings offered, each a spoken claim or a number/card on frame 0; the pick and why is written down. **script** (five present) + **eye** (shape)
10. Description has no hashtags. **script**

## B. Length, voice, pace (5 items)
11. Final mp4 is 30.0–45.0 s, 1080×1920, 30 fps, with sound (AAC). **script** (ffprobe)
12. One voice (Orion) speaks on 81–93% of the clip. **script** (speech share from Whisper word spans)
13. Voice pace 175–225 words a minute (his 198–225; Orion plans at 175). **script**
14. Whisper text matches the script (no dropped or extra words). **script**
15. Voice made in one request. **script** (one call logged)

## C. Hook (3 items)
16. Frame 0 already shows the hook: the first spoken word's caption is on by frame 2, or a number/counter/card is on frame 0. **script**
17. The opening claim is said in the first 2.0 s. **script** (word times)
18. The first new visual change lands by 1.0 s. **script** (check.py burst list)

## D. Captions, his boxed word-by-word style (12 items)
19. Font Figtree 800 at 71.5 px, letter spacing -0.5 px, scaleY 1.06, line height 80 px. **script** (reads the page's CSS)
20. Top band: two lines centred, baselines at y 383 and 461 (±4 px); one-line chunks about 4 px higher. **script** (rendered ink box)
21. Each word appears 3 frames after its spoken start (Whisper start × 30 + 3), ±1 frame. Measured 2026-12-11 on his 217 fitted words (median +3.2; middle half +1.4 to +7). Corrected from "4 frames before", which no word of his matched. **script**
22. Each word's first frame is faint (opacity 0.35) and blurred (4 px), sharp on the next. **script**
23. The line re-centres on the words shown so far. **script**
24. Past words turn grey (Figtree 500, #71716f, +0.1 px spacing) on the next word's entry frame. **script**
25. Chunks are 1–6 words. At least 70% end at a clause end (comma, full stop, or a pause of 0.3 s or more); the rest end on a content word, never on a small word (a, the, by, to, who…). Measured from his caption track: 40 of 56 chunks end at punctuation, the other 16 on content words. (Corrected 2026-12-11 from "all at a clause end", which his own reel does not do.) **script**
26. At most one boxed key word per chunk, and 75–95% of chunks have one (his 47 of 56 = 84%; the rest only link two ideas). Corrected 2026-12-11 from "every chunk", measured on his track. **script**
27. Key-word box: accent #e8a06a, 3.5 px stroke, fill rgba(232,160,106,0.22), 12 px side padding, word stays white. **script**
28. Two handles: 22 px orange circles with a 3 px white ring, top-left and bottom-right. **script**
29. The box comes on a few frames after its word and goes before the next chunk; the next chunk waits for it. **script**
30. Between chunks: 1–3 blank frames, then the first new word enters faint. **script**

## E. Look (7 items)
31. Background: near-black with a teal tint (most pixels in #050a0a–#0b1c1c), sparse drifting star dots 1–2 px, soft radial falloff. No grid. **script** (colour sample) + **eye**
32. Only one accent colour: #e8a06a (and its 0.22 fill). Wherever he used blue or gold, it is your accent colour. Neutrals are his: whites #ecece8–#f8f8f8, greys. **script** (no other saturated hue over 0.5% of any frame)
33. Small labels are grey mono caps, wide-tracked (about 22 px, 3 px spacing); orange tag in [ brackets ] where something is flagged. **script** (CSS) + **eye**
34. Stage pieces sit on glass panels (translucent grey, thin light border, one bright streak on the top edge) or dark cards with a light 3 px outline. **eye**
35. Nothing of his ships: no footage, frame, character, host, robot, finger, card art or words. No character of ours. **eye** + **script** (no image or video files in the build other than ours)
36. Every frame is drawn by code (HTML/SVG/CSS, or Blender). No image or video generator. **script** (build has no generated media)
37. Layout zones within ±20 px of his: captions top band (baselines 383/461), stage centre, counter and label zones from `formula.json` (counter box at 415,1209; label at y 1640). **script** (ink bounding boxes)

## F. Proof pieces (5 items)
38. Every number in the voice gets an on-screen counter or big number that lands when the word is said (±3 frames). **script**
39. Every named part gets a label that appears as the voice names it (±3 frames). **script** (word list vs label times)
40. Counter box and roll follow the measured counter (box 3 px stroke, digit slots, one unit a frame then the eased curve). **script** (against `formula.json`)
41. Each piece is chosen by what its line means (beat sheet maps every line to one piece). **script** (beat sheet complete) + **eye** (fit)
42. If the script has a "where this comes from" beat, a source list card shows source names, a tick on each sourced fact and a CUT tag on dropped ones, drawn in his style. **script** (card present when the beat is) + **eye**

## G. Camera, pacing (6 items)
43. Camera type picked per reel: one travelling space (his 7 of 17; the default) or hard cuts and 1–3 frame content swaps (his 9 of 17). **script** (beat sheet) + **eye**
44. Camera moves are only his measured ones: vertical push to the next station 6–25 frames (DeW3kuNM2v5, DeZ-ddqMWFE, DeRhrhdMuTh), whips 24–68 px over 3–14 frames, zoom punches ×1.04, pull-back ratio ×0.85, cards rising 87 px over 9 frames. No other move sizes. (Push and card rise added 2026-12-11: his main way of changing scene, 7 of 17.) **script** (timeline values)
45. Cuts and camera moves land on words (within 3 frames of a word start). **script**
46. A new thing on screen every 1.3–3.5 s (his median 2.45 s; his numbers, not our reel floors) **script** (check.py)
47. Quiet frames 18–72% (his median 62%) **script** (check.py)
48. Motion above 6 levels on 3.3–16.4% of frames (his median 7.3%). **script** (check.py)

## H. Sound (4 items)
49. Effects sit on words, not cuts: every hit within 3 frames of a word start. **script**
50. Effects sparse: none under the hook line, at most one every 2.0 s, only on proof words (counter lands, key word, CTA) **script**
51. Music bed: none (his default, 13 of 17) **script** (no bed track)
52. Loudness about -14 LUFS, true peak under -1 dBTP; effects 6–36 dB under the voice. **script** (ffmpeg loudnorm read)

## I. CTA and delivery (4 items)
53. CTA card on screen in the last 1.5 s: a send-to-a-friend card (his top two reels) **script**
54. CTA words in the voice match the card. **script**
55. Delivered as mp4 (never wav), with a short report: scores per piece, what passed, what didn't, what is untested. **script**
56. One topic line in a fresh session gives the mp4 on the first run, with no fixes by hand. **script** (run log)

## J. The real thing, broken down (6 items, added 2026-12-11 after the abstract fridge reel)
57. The real object is shown first, from a real-looking 3D model: reel.json names it under "object" (model file present, licence logged in LICENSES.md, a CC-BY credit written in the run). **script**
58. A breakdown is shown: at least 3 part labels, each on screen 0.6 s or longer, and his "… illustration" tag while the inside is shown. **script**
59. Labels in his style: one or two words in caps, the dot and text stay inside the frame (x 60–1020, text above y 520 never, dot y 560–1760) for every frame they show. **script**
60. The 3D layer covers every frame: bg frames >= reel frames, and the video layer leads by one frame (HyperFrames shows a video one frame late, measured 2026-12-11). **script**
61. Looks like his: a contact sheet of our frames next to frames from several of his reels (product shot, cutaway, label), read against his 17-reel guide, is looked at; objects look like the real ones (materials, size, parts). **eye**

62. Not busier or brighter than his: under the captions, bright pixels (above 60% white) at most 1.25x and strong edges at most 1.15x the highest of his reference reels (`scripts/busy.py`). Added 2026-12-11: the fridge reel was 37.6% bright against his 2-13%, which the person read as "noisy". **script**

## Not in the score
- **3D model renders:** 99.9% on both rulers (plain and dark-strict, `scripts/rulers.py`) plus a side-by-side looked at by eye, for every model render, before it goes into a reel. Mirrored shots are measured against his frames (numbers only); objects his reels don't show, against real reference pictures of the real object (scratch only). Reported next to this score.
- Style match against his frames (section 6B: captions 92.45%, opening 99.77%, editor 82.8% so far) is reported next to this score, never mixed into it.
- Whether the reel is good to watch is your call, not a checklist item.
