# Style entry: speedy_devv, reel DfwtI-Vs8NB
Built 2026-12-11 from the saved reel (56.5 s, 1080x1920, 30 fps) with rea-video and measure.py. Raw capture: source.md. Full look (background, type, palette, character) is in look.md, not here.

## In one line
A fully 3D-rendered talking-head explainer: a visor-wearing host and a red robot on a fixed set, a voice-over with word-by-word captions, every step as a labelled card, and proof numbers as on-screen counters, cut on the words with hard cuts and short whips, no music bed.

## Numbers (measured)
- Length 56.5 s; 1,695 frames. Motion above 6 levels: 8.4% of frames (base reference: 2.7%, the reference the check line was run against; `check.txt` does not record its name).
- Bursts (changes of any size): 42, one every 1.35 s (base: 29, every 3.11 s). Big changes: 20, median 2 frames long (base: 9, median 1). Quiet frames: 43% (base 83%).
- Changes by kind (measure.md table, 42 rows): hard cuts 10 (1 frame each); whips (horizontal slide, 24-43 px, 3 to 14 frames) 3; zoom punches 2 (x1.04 at 36.07 s; x0.85 at 50.87 s, 14 frames); the rest are content changes that land on a card, counter or label (1 to 28 frames; biggest 28 frames at 4.40 s, a counter tick; 24 frames at 12.33 s, the proof label).
- Words: 174 (Whisper), about 185 a minute. Voice active 81% of the reel, mean -17.1 dB, active -16.2 dB (vocals stem).
- Effects: 56 hits, 59.5 a minute; active 7% of the reel, active level -29.6 dB; hits on a visual change 0.17 (on a change within 0.25 s: 4 of 20 big changes). Median gap between hits 0.19 s; longest 10.48 s (the first hit is at 10.48 s, so the first 10 s are voice only).
- Music stem: active 2% of the reel, mean -54.1 dB, active -37.7 dB, level per 5 s -47 to -63 dB. Measured as no bed (see Sound).
- Mix: mean -17.1 dB, peak -0.7 dBFS (measure); earshot: -[label] integrated, true peak -0.6 dBTP, [label].

## Layout zones (1080x1920, by eye from the 1 fps sheet, ±50 px)
- Top status band, y about 60-150: the phone-style views counter (hook, 0-3 s), the step label ([label] ... [label], small, centred) and the [label] label (11-13 s). Top labels are small type in a dark pill.
- Stage, y about 170-1200: the host (close-up or mid), the cards (counters, reel grids, source list, cost card) and the robot, which sits low-right in most shots.
- Caption band, y about 1250-1400: word chunks, centred, one line.
- Lower third, y about 1400-1700: keyboard and laptop scenes; the cost card sits here in the 50-55 s shots.
- Bottom 220 px: no text (Instagram UI safe area not checked).

## Colour and type (recorded for the record only)
Dark moon-like set with a large orange planet, bold white sans captions, white selection box on the key word. Full detail in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Chunks of 1 to 3 words, centred in the caption band, replaced at the phrase end.
- The key word sits in a white box with dark text (selection box), the rest is plain white with a dark outline (estimated).
- Builds word by word on the voice (words.json gives each start and end: 174 words, 0.04 to 0.9 s each). Words line up within about 50 ms of the spoken word.
- Numbers and labels are put on screen as text cards, not as caption chunks (e.g. "…", "…", "…").
- Estimated, by eye: the caption is in the same font as the top labels, bold.

## Host
- [label] visor-wearing host on a fixed camera, mostly medium close-up, talking head with mouth movement synced to the voice (estimated by eye; no lip-sync tool was run).
- A red square robot as a second character, used as a prop and a foil (it stands next to the host, sometimes alone with its own captions; "…", "…", "…").
- The host moves very little: head tilt and a hand gesture on "…" and "…". "…" is not the answer; the host is a talking head with a moving card behind.

## Beat map
| Time (s) | Job | On screen | from 1 fps sheet + strips, by eye |
|---|---|---|---|
| 0.0-3.0 | hook claim (self, low) | host close-up, status counter 6/13/8 views top-left, captions "…" | estimated |
| 3.0-4.0 | proof, contrast | whip to a wide shot: "…" with robot, reel grid behind | measured whip at 3.03 |
| 4.0-6.0 | proof number | big counter "…" then "…" card over the reel grid | estimated |
| 6.0-7.4 | reaction | host "…" | measured change 6.07 |
| 7.4-11.2 | proof card | "…" over a reel grid; reel card "…" | measured hard cut 7.47 |
| 11.2-13.0 | the gap line | host "…"; label [label] | measured whip 11.30 |
| 13.0-16.0 | step 1 | [label]; robot "…" | estimated |
| 16.0-19.1 | question | host seated at a desk: "…" | measured hard cuts 15.97 and 19.13 |
| 19.1-23.4 | answer | "…"; [label], five thumbnails | estimated |
| 23.4-28.0 | step 2 | [label]; source list with a CUT: [label] tag | estimated |
| 28.0-31.0 | step 3 | [label]; red [label] cross badge | measured hard cut 29.0 |
| 31.0-35.0 | step 3 code | [label]; code card; keyboard with 26 zones | estimated |
| 35.0-38.0 | keyboard | [label]; "…" then "…" (robot on keys) | measured hard cut 36.97 and 38.03 |
| 38.0-41.0 | step 4 | [label]; fingerprint check frames | estimated |
| 41.0-46.0 | step 5 | [label]; frame counter ticks 0 to 4,714 | estimated |
| 46.0-50.0 | cost question | THE COST; host "…" | measured change 45.2 (whip) |
| 50.0-55.0 | answer | [label]; robot; cost card $0.02 / $0.08 / $0.09 | measured zoom x0.85 at 50.87 |
| 55.0-56.5 | CTA | [label]; FOLDER comment card with Post; host "…" | measured hard cut 55.1 |

## Hook (first 0-5 s)
Measured from `measure/words.json` (word start-end, seconds) and the measure.md change table (30 fps frames). What is on screen per word is by eye (1 fps sheet and strips), marked estimated where noted.

Words in 0-5 s (13 words; "…" starts at 5.18 s, just outside):
| word | start-end (s) | on screen |
|---|---|---|
| word 1 | 0.00-0.58 | host close-up, status counter "…" top-left; caption "…" in the centre band |
| word 2 | 0.64-1.04 | caption "…" |
| word 3 | 1.04-1.42 | caption "…"; a second counter row "…" arrives at 1.30 s (frame 39, measured change, 3 frames) |
| word 4 | 1.42-1.62 | caption "…" builds |
| word 5 | 1.62-1.86 | caption "…" |
| word 6 | 1.86-2.10 | caption "…"; third counter row "…" by about 2.1 s (estimated) |
| word 7 | 2.10-2.64 | caption "…"; hold |
| word 8 | 3.02-3.32 | cut at 3.03 s (frame 91): whip, host slides 43 px to the right over 3 frames into a wide shot with the robot; caption "…" |
| word 9 | 3.58-3.90 | frame 98 (3.27 s) 8-frame change: counter card with the reel grid behind; caption "…" |
| word 10 | 3.90-4.10 | caption "…"; hold |
| word 11 | 4.10-4.36 | counter "…" ticks up; the 4.40 s change (frame 132) is a 28-frame counter tick, the longest change in the first 10 s (measured) |
| word 12 | 4.36-4.80 | caption "…"; on screen the text reads "…" (estimated, by eye) |
| word 13 | 4.80-5.18 | counter "…" card; the caption is replaced at the phrase end |

Moves and cuts, 0-5.6 s (frame counts at 30 fps, from measure.md):
1. 0.00-1.30 (frames 0-38): static host close-up; nothing measured changes.
2. 1.30 (frame 39, 3 frames): counter row 2 appears, look change only.
3. 3.03 (frame 91, 3 frames): whip, +43 px horizontal, peak motion 76%, into the "…" wide shot.
4. 3.27 (frame 98, 8 frames): look change, reel grid behind the host appears.
5. 4.40 (frame 132, 28 frames): counter tick, slow (0.93 s).
6. 6.07 (frame 182, 4 frames): look change into "…" host close-up.
7. 7.47 (frame 224, 1 frame): hard cut to the "…" grid card.

Pattern: six changes in 5.6 s, one every 0.9 s, on the words "…" (3.03), "…" (4.40), "…" (6.07) and "…" (7.47). The changes land on the word that starts the next claim, not on the mid-word.

The "…" line (11.24-12.98 s):
- "…" 11.24-11.58; "…" 11.72-12.02; "…" 12.02-12.42; "…" 12.42-12.76; "…" 12.76-12.98.
- 11.30 s (frame 339, 9 frames): whip -68 px, peak 76%, from the "…" card into the host close-up (measured; the whip hit 11.09 s lands on "…", 0.15 s before "…").
- 11.87 s (frame 356, 8 frames): look change: the top label [label] is on screen; the caption box goes onto "…" (white selection box on the key word; estimated, by eye).
- 12.33 s (frame 370, 24 frames): the longest change in the line, look change (estimated: the caption "…" builds and the host's mouth opens wide on "…").
- The line itself has no effect hit: the effects are 10.48, 10.79, 10.89, 11.09 (before the line) and then nothing until 17.85. The line is voice and caption only, and the top label is the only other thing on screen.
- Where it lands in the hook: at 11.7 s, not in the first 5 s. The 0-5 s hook is the claim and the proof numbers; the gap line comes after 11 s of proof (see filings.md for the hook analysis).

Hook formula (the reel's own shape, in slots): {contrarian claim about your own posts} -> "…" -> {your proof number} -> "…" -> "…" -> "…" -> step one.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Counter stack (views rows added) | 0-2.5 | 3 rows added at 0, 1.3, about 2.1 s; 3 frames for the first change | `components.md` counter |
| Horizontal whip (host or card) | 3.03, 11.30, 45.2 | +43 px (3 frames), -68 px (9 frames), -34 px (14 frames); peaks 76%, 76%, 74% |  §6 whip |
| Number tick | 4.40 (28 fr), 40.93 (5 fr), 53.7 (13 fr) | counters tick up over 0.2-0.9 s | counter, `components.md` |
| Step label (top, centred) | 13, 23, 31, 38, 41, 46, 50 | label changes on the step word, 6-10 frames | top label |
| Keyboard zone taps | 31.25-34.9 | [label]; key-press clicks on the word "…", "…", "…" | keycap  |
| Hit on the word | 10.48-56.41 | 56 hits, mostly on the word itself, not on a change | sound map |
| Frame counter | 41-46 | 0 to 4,714 frames, ticking on the spoken "…" (43.2-44.8 s) | counter |
| Cost card build | 50-55 | $0.02, $0.08, $0.09 in order on successive frames (strips) | card |
| Zoom punch | 36.07 (x1.04, 1 fr), 50.87 (x0.85, 14 fr) | slow out to 0.85 on the cost card | camera |

## Transitions
- Hard cut (1 frame): 10 changes (7.47, 13.80, 15.97, 19.13, 29.00, 36.97, 38.03, 47.47, 51.73, 55.10 s).
- Horizontal whip (slide 24-68 px, 3-14 frames): 3 changes (3.03, 11.30, 45.20 s).
- Zoom punch: 2 (36.07 x1.04; 50.87 x0.85 over 14 frames).
- Look-only content change (1-28 frames): the rest, mostly the card swaps (6.07, 11.87, 12.33, 27.33, 35.27, 54.23).
- No flash, glitch, wipe, shatter, morph, light leak or blur seen in the measurements or on the strips (checked by eye on strips-0 and strips-1).

## Pacing
- A new thing every 1.35 s (bursts, measured); quiet 43%.

|---|---|---|
| picture moments (count / 10 s) | 77 (13.6 / 10 s) | 191 (21.9 / 10 s) |
| median gap between picture moments | 0.53 s | 0.40 s |
| 90th-percentile gap | 1.67 s | 0.83 s |
| longest gap | 3.17 s (24.2-27.4 s) | 1.03 s |
| first moment | 0.17 s | 0.03 s |
| moments in the first 2 s | 2 | 5 |


## Sound
- Voice: one voice-over, the host's line on screen; earshot tags all three sections "…", so it is probably a synthetic voice (machine-heard, not confirmed by ear). Voice active 81% of the reel, active level -16.2 dB.
- Effects: 56 hits, 59.5 a minute, 18 to 1,179 ms long, median gap 0.19 s; the first at 10.48 s. Levels under the voice 6.1-36.2 dB (median 11.3 dB).
- Music: no bed. Music stem active 2% of the reel, mean -54.1 dB. Earshot tags "…" and "…" describe the effects layer, not a bed (low trust). Earshot's beat tracker gives [label] with no steady beat grid; measure.md's tempo estimate ([label], strength 6.9) disagrees. Treat tempo as not measured.
- Swells and drops: none of 6 dB or more; no drops. Voice gaps of 0.3 s or more: 0.70, 18.95, 43.10 s (measured); earshot also flags 40.85, 41.70, 48.95 s.

## Sound map (one row per effect hit; the kinds are rule-of-thumb guesses from measure/sfx.md; nobody has listened yet)
Columns: t, frame, kind (guess), level under the voice (dB), the word said, the measured moment, the measured change, length, brightness, noisiness, listened.
| t (s) | frame | kind (rule-of-thumb) | under voice (dB) | word said | moment (measured) | measured change | length (s) | brightness Hz start→later | noisiness 0-1 | listened? |
|---|---|---|---|---|---|---|---|---|---|---|
| 10.48 | 314 | pop | 11.6 | 18 | entrance / small change | look change | 0.241 | 1058→1262 | 0.01 | no |
| 10.79 | 324 | tick | 11.8 | million. | word only | none | 0.042 | 1059→2176 | 0.01 | no |
| 10.89 | 327 | pop | 11.3 | million. | word only | none | 0.14 | 1110→1074 | 0.01 | no |
| 11.09 | 333 | hit | 11.2 | million. | big change | horizontal move -68px@180w (whip/slide) | 0.441 | 792→803 | 0.0 | no |
| 17.85 | 536 | click | 16.9 | keyboard | word only | none | 0.026 | 3077→2970 | 0.22 | no |
| 18.01 | 540 | click | 17.5 | know | word only | none | 0.025 | 4550→3392 | 0.4 | no |
| 18.21 | 546 | tick | 14.4 | know | word only | none | 0.019 | 4974→4788 | 0.18 | no |
| 18.6 | 558 | click | 19.7 | key | word only | none | 0.026 | 5408→3212 | 0.3 | no |
| 18.77 | 563 | click | 20.0 | I | word only | none | 0.035 | 4168→3933 | 0.27 | no |
| 18.96 | 569 | tick | 17.4 | meant? | hard cut | hard cut | 0.048 | 2054→1744 | 0.15 | no |
| 19.15 | 574 | hit | 25.2 | Ooh, | hard cut | hard cut | 1.179 | 982→1358 | 0.09 | no |
| 21.2 | 636 | pop | 13.8 | openings | word only | none | 0.118 | 1028→1477 | 0.03 | no |
| 21.41 | 642 | tick | 21.4 | openings | word only | none | 0.035 | 1143→2133 | 0.04 | no |
| 22.63 | 679 | pop | 6.8 | that | word only | none | 0.18 | 1734→1740 | 0.0 | no |
| 31.25 | 938 | click | 26.6 | code | word only | none | 0.039 | 3234→2806 | 0.22 | no |
| 31.35 | 940 | tick | 10.5 | code | word only | none | 0.041 | 2283→2412 | 0.08 | no |
| 31.48 | 944 | hit | 17.4 | that | entrance / small change | look change | 0.113 | 3813→5278 | 0.21 | no |
| 31.68 | 950 | tick | 18.6 | draws | entrance / small change | look change | 0.057 | 1114→3229 | 0.05 | no |
| 31.96 | 959 | tick | 18.7 | every | word only | none | 0.02 | 4740→2862 | 0.15 | no |
| 32.07 | 962 | tick | 9.9 | every | entrance / small change | look change | 0.038 | 1125→1612 | 0.03 | no |
| 32.49 | 975 | tick | 9.9 | frame. | entrance / small change | look change | 0.034 | 1574→3184 | 0.07 | no |
| 32.68 | 980 | tick | 17.6 | One | entrance / small change | look change | 0.031 | 2816→2124 | 0.19 | no |
| 32.78 | 983 | tick | 16.5 | One | entrance / small change | look change | 0.033 | 2338→3327 | 0.13 | no |
| 32.88 | 986 | tick | 11.3 | One | entrance / small change | look change | 0.041 | 1261→3946 | 0.05 | no |
| 33.06 | 992 | click | 19.6 | One | entrance / small change | look change | 0.03 | 3126→2945 | 0.24 | no |
| 33.17 | 995 | tick | 11.5 | keyboard, | word only | none | 0.034 | 1047→1485 | 0.04 | no |
| 33.81 | 1014 | click | 36.2 | 26 | word only | none | 0.025 | 2957→2494 | 0.25 | no |
| 33.9 | 1017 | tick | 11.4 | 26 | word only | none | 0.044 | 1344→1324 | 0.04 | no |
| 34.01 | 1020 | tick | 10.9 | 26 | word only | none | 0.039 | 1058→1374 | 0.01 | no |
| 34.11 | 1023 | tick | 11.8 | invisible | word only | none | 0.045 | 1057→1697 | 0.0 | no |
| 34.21 | 1026 | pop | 9.8 | invisible | word only | none | 0.137 | 1340→1380 | 0.04 | no |
| 34.4 | 1032 | tick | 8.8 | invisible | word only | none | 0.032 | 1493→3404 | 0.05 | no |
| 34.5 | 1035 | tick | 9.9 | invisible | word only | none | 0.042 | 1068→1605 | 0.01 | no |
| 34.61 | 1038 | tick | 9.0 | zones. | word only | none | 0.039 | 1056→1503 | 0.01 | no |
| 34.7 | 1041 | tick | 10.3 | zones. | word only | none | 0.041 | 1238→1906 | 0.03 | no |
| 34.8 | 1044 | tick | 8.7 | zones. | word only | none | 0.037 | 1066→3497 | 0.01 | no |
| 34.9 | 1047 | tick | 8.5 | zones. | word only | none | 0.042 | 1062→2493 | 0.01 | no |
| 35.1 | 1053 | hit | 6.1 | zones. | big change | look change | 0.434 | 792→805 | 0.0 | no |
| 40.38 | 1211 | hit | 11.2 | fix | word only | none | 0.451 | 794→1025 | 0.0 | no |
| 43.2 | 1296 | tick | 9.0 | 4 | word only | none | 0.033 | 1220→1741 | 0.05 | no |
| 43.31 | 1299 | tick | 9.7 | 4 | word only | none | 0.041 | 1145→2446 | 0.03 | no |
| 43.41 | 1302 | tick | 10.5 | 4 | word only | none | 0.039 | 1164→1796 | 0.02 | no |
| 43.51 | 1305 | tick | 9.4 | 4 | word only | none | 0.041 | 1371→2739 | 0.02 | no |
| 43.61 | 1308 | tick | 9.3 | ,700 | word only | none | 0.033 | 1222→2316 | 0.02 | no |
| 43.71 | 1311 | pop | 8.5 | ,700 | word only | none | 0.127 | 1120→1120 | 0.01 | no |
| 43.91 | 1317 | tick | 9.5 | ,700 | word only | none | 0.041 | 1138→1653 | 0.01 | no |
| 44.0 | 1320 | tick | 8.7 | ,700 | word only | none | 0.038 | 1063→1710 | 0.01 | no |
| 44.11 | 1323 | pop | 8.4 | ,700 | word only | none | 0.135 | 1103→1103 | 0.01 | no |
| 44.3 | 1329 | tick | 9.7 | ,700 | word only | none | 0.038 | 1126→2063 | 0.01 | no |
| 44.4 | 1332 | tick | 11.4 | ,700 | word only | none | 0.029 | 1384→2150 | 0.03 | no |
| 44.5 | 1335 | pop | 8.3 | frames. | word only | none | 0.138 | 1234→1557 | 0.02 | no |
| 44.7 | 1341 | hit | 7.3 | frames. | word only | none | 0.446 | 800→801 | 0.0 | no |
| 53.7 | 1611 | pop | 11.7 | pick | entrance / small change | look change | 0.194 | 1741→1747 | 0.0 | no |
| 55.13 | 1654 | whoosh up | 10.3 | and | hard cut | hard cut | 0.236 | 4546→5856 | 0.33 | no |
| 55.71 | 1671 | whoosh up | 19.2 | send | word only | none | 0.458 | 4841→6133 | 0.45 | no |
| 56.23 | 1687 | whoosh | 30.3 | (gap after "…") | word only | none | 0.138 | 5203→4865 | 0.46 | no |

Voice silences of 0.3 s or more: 0.70-1.00 s (after "…"; no effects; music none); 18.95-19.25 s (after "…"; effects 18.96, 19.15); 43.10-43.40 s (after "…", effects 43.20, 43.31). Also 40.85, 41.70, 48.95 s (earshot, 0.3 s drops).
Music drops: none. Music swells: none.
Placement rules this reel follows (counted):
1. No effects in the first 10.4 s (0 of 10 s). The hook is voice and cards only.
2. Effects go on words, not on changes: 41 of 56 hits land on a word with no measured visual change; 10 on a small change, 3 on a hard cut, 2 on a big change.
3. The gap line "…" has no effect hit (0 of 1.7 s); the only effect before it is the whip hit at 11.09 s on "…".
4. Keyboard scene (31-35 s) is the densest run: 23 hits between 31 and 35 s, on "…", "…" and "…".

## Signature moments
1. The three-row views counter at the opening: the proof builds row by row, 3 frames each.
2. The label [label] on the host's "…" line, with the key word in a white selection box.
[label] labels at the top of the frame, the robot as a silent partner, a step counter that never changes its layout.
4. The 26-zone keyboard scene with a key tap on each word.
5. The cost card ticking $0.02 -> $0.08 -> $0.09 and the frame counter going to 4,714.

## What to copy (mechanics only)
- The opening: a self-deprecating claim, then a proof counter that builds in rows (the whip and the counter tick).
- The gap line with its top label and the key-word box; then the request "…" as the promise.
- The step cards with a top label and a silent robot counterpart.
- Effects placed on words, nothing on the hook's first 10 s, one whip on the gap line's lead word.
- The CTA card: a keyword card with a Post button and a host line repeating the keyword.

## What not to copy
- Their characters (the host, the robot), their set, their colours, their type, their card art, their numbers and claims.
- Their script's specific steps and words ("…").

## Dimension check
| Dimension | Status |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured (measured frames 0-7.5 s; cover by eye: host close-up with the counter; pattern interrupt is the whip at 3.03 s) |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured (whips 3, zoom punches 2, no shake, no ramp, no stutter, no reverse, no zoom-through) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured (hard cuts and whips only; others absent, looked on strips) |
| Layout (zones, split, PiP, grid, depth, 3D, safe areas) | captured (zones estimated by eye; grid cards behind the host; 3D set; safe area not checked) |
| Type (kinetic, label pops, tickers, progress, highlight, stickers) | captured (captions, top labels, counter ticks, the white selection box; progress bars not seen) |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only (not in this entry) |
| Elements (components, characters, mascots, props, icons) | captured (host, robot, keyboard, laptop, cards, FOLDER comment card) |
| Rhythm (new thing every N s, cuts on beats or words, silences) | captured (bursts 1.35 s; cuts on words; 3 voice gaps; no beat grid) |
| Sound (music, effects, voice pace and energy) | captured (no bed; 56 hits; voice 185 wpm, synthetic by ear-tag) |
| Story (script shape, CTA, loop, branding, description, numbers) | captured (hook claim, proof, gap, step list, cost, CTA; description: 3 lines, no hashtags) |

## Seen on the slow pass
The 2 fps sheet was read for the first 0-12 s and matches the strips: the three counter rows build in the first 2 s, the robot is in most shots from 13 s on. Nothing new beyond the strips was recorded (the slow pass was not read for every second).

## Not captured / uncertain
- Views on this reel: 299K from the grid (2026-12-10), not checked against the page.
- Likes and comments: API numbers via yt-dlp (6,048 and 8,960), not read off the page.
- The reference the check.txt line was run against is not named in the file.
- Machine-heard kinds for all 56 hits are guesses; nobody has listened to them (sfx-hits.mp3 and music-stem.mp3 are in measure/).
- Tempo: not measured (earshot [label] vs measure [label], disagreeing; no steady beat grid).
- Voice: synthetic by the machine tag only; not confirmed.
- Captions and label placements: estimated by eye from the sheets; no pixel measurement of the caption font size.
- The rea-video transcript had mis-hearings; the Whisper timings are the source of truth for words.
- "…" is never spoken (on screen only); "…" is spoken, the counter reads 4,714.
- The 4 short gaps and the 0.3 s drops: earshot's list (0.70, 40.85, 41.70, 48.95 s) does not fully match the measured voice silences (0.70, 18.95, 43.10 s).
- Not checked: Instagram UI safe areas; the description on a phone (what shows before "…").
