# Style entry: speedy_devv, reel DfrdxmWMhY4
Built 2026-12-11 from the saved reel (115.1 s, 1080x1920, 30 fps in the measure, 60 fps in earshot) with rea-video and measure.py. Raw capture: source.md. Full look (background, type, palette, character) is in look.md, not here.
Same creator and house style as DgSLa9rh9Y3 (cartoon host, word captions on the top band, boxed key word, cards on a black ground). This reel adds a longer runtime, a lot of spec-card and comparison work, and no 3D aerial scenes: the look is flat motion graphics on black.

## In one line
[label]-second explainer on how to read a processor name: two laptop cards open the reel, then a CPU die, a list of spec cards and a quick test; the host and the captions run the claims, the cards carry the proof, effects sit on the words, and a soft music bed sits about 20 dB under the voice.

## Numbers (measured)
- Length 115.1 s; 3,451 frames at 30 fps (measure.py). Motion above 6 levels: 3.8% of frames (check.py; base reference 2.7%).
- Bursts (check.py): 47, one every 2.45 s (base: 29, every 3.11 s). Big changes: 2, median 14 frames (base: 9, median 1). Quiet frames: 66% (base 83%). measure.py: 47 bursts, 2 big, 65.7% quiet (same detector result as check.py here).
- Changes by kind (measure.md table, 40 rows): horizontal slides 3 (-38 px at 19.17 s, 40 frames with a flash; -27 px at 94.0 s, 6 frames; -18 px at 80.33 s with a content change); one vertical slide (-85 px at 83.27 s, 6 frames); flashes 3 (11.0 at 21.07 s; 13.4 at 59.47 s, 7 frames; 13.9 with the whip at 19.17 s); one zoom (x0.85 at 92.53 s, 8 frames, not in the flash list); the rest are content changes (look only) of 2 to 33 frames, the biggest 33 frames at 26.37 s (a card build) and 27 frames at 28.70 s (a spec card with a shift of -18, -21 px).
- Words: 394 (Whisper timings in measure/words.json), about 206 a minute over 115 s. Voice active 87% of the reel, mean -17.2 dB, active -16.6 dB (vocals stem).
- Effects: 80 hits (sound-map.md; sfx.md keeps 80), 41.7 a minute. Active 5% of the reel, active level -25.2 dB. Median gap 0.51 s; longest 8.98 s (the first hit is at 4.33 s, so the first 4.3 s are voice and cards only). Hits on a visual change: 0.16 (measure); 0 of 2 big changes have a hit within 0.25 s (sound-map).
- Music stem: active 73% of the reel, mean -37.5 dB, active -36.2 dB, level per 5 s from -34 to -43 dB. Music sits about 20 dB under the voice (active means -36.2 vs -16.6 dB). Measured as a bed (see Sound).
- Mix: mean -17.1 dB, peak -1.5 dBFS (measure.py). earshot: -[label] integrated, true peak -0.4 dBTP (codec overshoot on decoded audio), [label].
- Silences: one voice gap of 0.3 s or more (measured) at 74.95-75.25 s, after "…". Music drops: 58.65-59.55 s (14.0 dB, at "…") and 93.15-94.25 s (16.3 dB, at "…"). Swells: none of 6 dB or more.

## Layout zones (1080x1920, by eye from the 1 fps sheet, about +/- 50 px)
- Caption band, y about 300-420: word chunks of 1 to 3 words, centred, one line at a time (estimated; the same band as DgSLa9rh9Y3).
- Stage, y about 480-1400: the laptop mock-up cards (two side by side, then one), the die renders with labels, the spec cards and the bar charts.
- Host, y about 1450-1920: the cartoon host in the lower third. Absent for the first ~17 s (cards only, sheet row 1), then in most frames to the end.
- Top labels: small centred captions on the card (the step words "…", "…", "…") sit above the card, not in a band.
- Instagram UI safe areas: not checked.

## Colour and type (recorded for the record only)
Black ground in almost every frame (the sampled frames at 2, 30, 60 and 100 s are 64 to 90% pure black), white captions with a boxed key word, light-grey and white card text, pale blue table cells and a red host shirt. Full detail in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Word-by-word build on the voice: words.json gives each start and end (394 words, 0.1 to 0.9 s each). Words line up within about 50 ms of the spoken word.
- Chunks of 1 to 3 words, centred, replaced at the phrase end. Numbers and names are shown on the cards ("…", "…", "…", "…"), not as captions.
- The key word sits in a box (the box's look is in look.md); the rest is plain white (estimated).
- Captions are sentence case, with a few capitals on the card labels ([label]) and on the spec cards ([label]).

## Host
- The same cartoon 3D figure as DgSLa9rh9Y3 (red shirt, green visor glasses), in the lower third, on a fixed camera.
- Moves: pointing up on "…", hands out and shrugging on "…", crossed arms on the decode lines, a flex (arms bent) on "…" and "…", a wave of the hands on "…". Head and mouth movement by eye; no lip-sync tool was run.
- Absent for the first ~17 s (laptop cards only), then in most frames. "…" is not the answer for the whole reel.

## Beat map
| Time (s) | Job | On screen | from word timings + 1 fps sheet |
|---|---|---|---|
| 0.0-7.0 | the hook: two laptops and the claim | two laptop cards with % bars (one i7, one i5); captions "…" | bars tick up on each second (1.6, 4.6, 7.7 on the first card, estimated from the sheet) |
| 7.0-12.0 | the claim is wrong | crown icons and bars; a chip icon; "…" | measured change at 7.5 s (8 frames), 8.83 s (18 frames) |
| 12.0-15.0 | the promise: read a processor name | "…" name card | measured change at 9.87 s (6 frames); card build |
| 15.0-22.0 | the kitchen analogy | CPU die render, "…"; Premiere and game badges | measured change at 15.47 s (24 frames, peak 39%) |
| 22.0-28.0 | the transistors and the size | transistor die, "…" size card | measured whip at 19.17 s (-38 px, 40 frames, flash 13.9) |
| 28.0-34.0 | cores are the cooks | core grids: 7 cores, 14 cores, one cook per core | measured change at 26.37 s (33 frames), 28.70 s (27 frames) |
| 34.0-42.0 | cache is the counter | cache card with [label] and the cache grid | measured change at 33.8 s (4 frames) |
| 42.0-47.0 | the tier: i3, i5, i7, i9 | tier chips light up in turn; plane-class analogy | measured change at 34.6 s (3 frames) |
| 47.0-54.0 | the generation: 13 is the most important number | generation timeline 8 to 13, the 13 highlighted; rank 700 | measured change at 53.9 s (12 frames) |
| 54.0-69.0 | the letters: [label] | spec cards for each letter with battery, performance and overclock labels, a [label] and [label] table | measured changes at 54.9, 56.4, 57.9, 59.5 s (flash 13.4), 61.0, 63.5 s |
| 69.0-75.0 | the brands | Intel Core Ultra, AMD Ryzen 5 7 9, Apple M with Pro and Max | measured change at 72.0 s, 74.7 s |
| 75.0-92.0 | the quick test and the three checks | "…", benchmark cards (single-core, multi-core), a cooling caveat | measured change at 75.1 s (26 frames peak), push at 83.27 s (-85 px vertical) |
| 92.0-104.0 | the caveat and back to the two laptops | thin-laptop cooling bar; two laptop cards again; "…" | zoom x0.85 at 92.53 s (8 frames), whip -27 px at 94.0 s |
| 104.0-115.0 | the close | "…", host | measured change at 98.3 s (6 frames) |

## Hook (first 0-5 s)
Measured from `measure/words.json` (word start-end, seconds) and the measure.md change table (30 fps frames). What is on screen per word is by eye (1 fps sheet and strips), marked estimated where noted.

| word | start-end (s) | on screen |
|---|---|---|
| word 1 | 0.00-0.90 | two laptop cards; the first card has a 1.6% bar counter (estimated from the sheet) |
| word 2 | 1.50-2.50 | a second card appears; the bars count up on each second (4.6%, 7.7%, 10.7%, estimated) |
| word 3 | 3.20-3.60 | a pause; the bars keep counting |
| word 4 | 3.60-4.80 | the crown icon sits on the i7 card; first effect at 4.33 s ("…", pop, 3.6 dB under the voice) |
| word 5 | 5.40-6.70 | the i5 card's bar climbs toward 100% (estimated) |

Moves and cuts, 0-5 s (frame counts at 30 fps, from measure.md): no measured change before 7.5 s; the first is a content change at 7.5 s (8 frames, shift -8 px). The hook is a counter/bar build on two static laptop cards, with the host absent; the first change is the crown and bar build, not a cut.

Pattern: the hook runs on voice and card build only. The first effect comes at 4.33 s, inside the hook.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Bar counters tick per second | 0-12 | the laptop bar counters rise by about 3 points each second (estimated from the sheet) | counter (components.md) |
| Card build | 9.87, 15.47, 26.37, 28.70 s | the card fills or shifts in 6 to 33 frames | card entrance (components.md) |
| Horizontal whip | 19.17 (-38 px, 40 frames with flash 13.9), 94.0 (-27 px, 6 frames) | the card slides across the frame |  §6 whip |
| Vertical slide | 83.27 (-85 px, 6 frames) | the card slides up to the next stage | slide (estimated kit piece: a push) |
| Flashes | 21.07 (11.0), 59.47 (13.4, 7 frames), 19.17 (13.9) | bright frames on a card swap | transition, §7 flash |
| Zoom | 92.53 (x0.85, 8 frames) | a single pull back on the closing cards | camera |
| Spec card sequence | 54-69 | one letter card after another ([label]), each with a table of its label | card sequence (components.md) |
| Die blur and fade | 22-28 (estimated, strips-0) | the pink die blurs into dark slabs across about 5 frames | blur transition (estimated; not in the kit) |

## Transitions
- Hard cuts and content swaps (1 to 3 frames): most of the 40 rows.
- Whips: 19.17 s (-38 px, 40 frames), 94.0 s (-27 px, 6 frames), 83.27 s vertical (-85 px, 6 frames).
- Flashes: 21.07 s (11.0), 59.47 s (13.4), 19.17 s (13.9).
- Zoom x0.85: 92.53 s (8 frames).
- Blur and fade: the die view at 22-28 s (estimated, by eye on strips-0).
- No glitch, wipe, shatter, morph or dip to dark seen in the measurements (checked by eye on strips-0 and strips-1).

## Pacing
- Picture moments (find_moments.py --fine --max 0): 207 moments, 18.1 per 10 s. Median gap 0.43 s, 90th-percentile gap 1.17 s, longest 2.97 s (about 75.5 s, the "…" line and the silence at 74.95 s). First moment 0.07 s; moments in the first 2 s: 3.
- Measure.py bursts: one every 2.45 s; check.py: one every 2.45 s (same).

|---|---|---|
| picture moments (count / 10 s) | 207 (18.1 / 10 s) | 191 (21.9 / 10 s) |
| median gap between picture moments | 0.43 s | 0.40 s |
| 90th-percentile gap | 1.17 s | 0.83 s |
| longest gap | 2.97 s (about 75.5 s) | 1.03 s |
| first moment | 0.07 s | 0.03 s |
| moments in the first 2 s | 3 | 5 |



## Sound
- Voice: one voice-over, the host reads the lines; earshot tags the voice as "…" and "…" (machine-heard, not confirmed by ear). Voice active 87%, active level -16.6 dB. About 206 words a minute (Whisper timings).
- Effects: 80 hits kept, 41.7 a minute. Kinds are rule-of-thumb guesses from measure/sfx.md: click 25, tick 16, pop 12, whoosh 12, hit 10, thud 2, whoosh down 1, whoosh up 1, ding 1. Lengths in sfx.md; first hit 4.33 s; median gap 0.51 s, longest 8.98 s.
- Music: a bed under the voice, present 73% of the reel (stem active 73%, active level -36.2 dB, about 20 dB under the voice). Level per 5 s from -34 to -43 dB, no swell of 6 dB or more; drops at 58.65-59.55 s (14.0 dB) and 93.15-94.25 s (16.3 dB). Tempo not measured: measure.py [label] (strength 3.4), earshot [label], rea-video's read [label] (labelled "…"), and earshot finds no steady beat grid (pulse clarity 0.04 < 0.15). earshot's section tags, machine-heard (low trust): "…", "…", "…" throughout; "…" and "…" on some sections.
- Voice silences of 0.3 s or more (measured): 74.95-75.25 s (after "…"; no effects, bed 19.8 dB under). The earshot tail is 0.7 s.

## Sound map (one row per effect hit; the kinds are rule-of-thumb guesses from measure/sfx.md; nobody has listened yet)
Columns as in measure/sound-map.md: t, frame, kind (guess), level under the voice (dB), the word said, the moment (measured), the measured change, the beat (reviewer, if any). The full profile of each hit is in measure/sfx.md.

| t (s) | frame | kind | level under the voice (dB) | word | moment | measured change | beat (reviewer) |
|---|---|---|---|---|---|---|---|
| 4.33 | 130 | pop | 3.6 | the | on the word only (no measured change) | - | - |
| 9.22 | 277 | whoosh | 17.8 | nothing. | on the word only (no measured change) | - | - |
| 9.45 | 284 | click | 12.0 | nothing. | on the word only (no measured change) | - | - |
| 9.91 | 297 | whoosh | 22.7 | Let | entrance / small change | content change (look) | - |
| 11.41 | 342 | hit | 11.0 | name. | on the word only (no measured change) | - | - |
| 12.44 | 373 | pop | 6.6 | as | on the word only (no measured change) | - | - |
| 12.65 | 380 | click | 14.9 | child's | on the word only (no measured change) | - | - |
| 17.17 | 515 | tick | 21.7 | that | entrance / small change | content change (look) | - |
| 19.82 | 595 | pop | 11.5 | are | on the word only (no measured change) | - | - |
| 21.44 | 643 | click | 9.2 | about | on the word only (no measured change) | - | - |
| 22.16 | 665 | tick | 5.8 | of | on the word only (no measured change) | - | - |
| 25.16 | 755 | click | 5.5 | more | on the word only (no measured change) | - | - |
| 25.59 | 768 | click | 5.4 | at | on the word only (no measured change) | - | - |
| 25.76 | 773 | whoosh | 8.1 | the | on the word only (no measured change) | - | - |
| 26.16 | 785 | whoosh down | 4.4 | time. | entrance / small change | content change (look) | - |
| 26.42 | 793 | thud | 23.0 | The | entrance / small change | content change (look) | - |
| 27.35 | 820 | pop | 4.5 | how | on the word only (no measured change) | - | - |
| 27.53 | 826 | tick | 9.2 | fast | on the word only (no measured change) | - | - |
| 27.72 | 832 | pop | 3.5 | fast | on the word only (no measured change) | - | - |
| 27.87 | 836 | tick | 5.8 | each | on the word only (no measured change) | - | - |
| 28.16 | 845 | tick | 6.1 | cook | on the word only (no measured change) | - | - |
| 28.3 | 849 | tick | 17.6 | works. | on the word only (no measured change) | - | - |
| 28.48 | 854 | tick | 4.3 | works. | entrance / small change | content change (look) | - |
| 28.58 | 857 | thud | 5.0 | works. | entrance / small change | content change (look) | - |
| 28.74 | 862 | tick | 5.6 | And | entrance / small change | content change (look) | - |
| 29.59 | 888 | tick | 24.3 | is | on the word only (no measured change) | - | - |
| 32.59 | 978 | hit | 9.8 | within | on the word only (no measured change) | - | - |
| 32.91 | 987 | whoosh | 10.5 | reach. | on the word only (no measured change) | - | - |
| 35.58 | 1067 | click | 8.6 | (gap after "…") | on the word only (no measured change) | - | - |
| 36.18 | 1085 | tick | 9.0 | (gap after "…") | on the word only (no measured change) | - | - |
| 36.93 | 1108 | click | 8.1 | 13700H. | on the word only (no measured change) | - | - |
| 42.26 | 1268 | pop | -3.2 | Like | on the word only (no measured change) | - | - |
| 44.26 | 1328 | click | 16.2 | 13 | on the word only (no measured change) | - | - |
| 44.45 | 1334 | hit | 19.8 | is | on the word only (no measured change) | - | - |
| 45.9 | 1377 | pop | 5.7 | And | on the word only (no measured change) | - | - |
| 46.83 | 1405 | tick | 17.3 | important | on the word only (no measured change) | - | - |
| 48.54 | 1456 | click | 18.9 | 700 | on the word only (no measured change) | - | - |
| 51.32 | 1540 | click | 20.1 | bigger | on the word only (no measured change) | - | - |
| 51.73 | 1552 | click | 18.2 | number, | on the word only (no measured change) | - | - |
| 53.59 | 1608 | click | 11.9 | last | on the word only (no measured change) | - | - |
| 57.88 | 1736 | pop | -3.7 | HX | entrance / small change | content change (look) | - |
| 61.21 | 1836 | click | 5.3 | can | entrance / small change | content change (look) | - |
| 64.36 | 1931 | hit | 2.9 | -in | on the word only (no measured change) | - | - |
| 68.41 | 2052 | click | 9.9 | Ultra. | on the word only (no measured change) | - | - |
| 68.59 | 2058 | whoosh | 11.3 | Ultra. | on the word only (no measured change) | - | - |
| 72.26 | 2168 | pop | 3.6 | Apple | entrance / small change | content change (look) | - |
| 73.87 | 2216 | pop | 9.3 | Pro | on the word only (no measured change) | - | - |
| 74.37 | 2231 | pop | 3.5 | Max | on the word only (no measured change) | - | - |
| 77.04 | 2311 | click | 9.4 | (gap after "…") | on the word only (no measured change) | - | - |
| 77.32 | 2320 | click | 11.5 | (gap after "…") | on the word only (no measured change) | - | - |
| 77.83 | 2335 | click | 14.8 | 1235U. | on the word only (no measured change) | - | - |
| 77.93 | 2338 | click | 12.7 | 1235U. | on the word only (no measured change) | - | - |
| 79.04 | 2371 | tick | 3.6 | gaming? | on the word only (no measured change) | - | - |
| 79.89 | 2397 | whoosh | 4.7 | The | entrance / small change | content change (look) | - |
| 80.1 | 2403 | hit | 4.2 | gives | entrance / small change | content change (look) | - |
| 80.23 | 2407 | tick | 6.3 | gives | entrance / small change | content change (look) | - |
| 81.3 | 2439 | hit | 3.0 | for | entrance / small change | content change (look) | - |
| 82.69 | 2481 | hit | 3.5 | big | on the word only (no measured change) | - | - |
| 86.1 | 2583 | tick | -0.7 | Generation. | on the word only (no measured change) | - | - |
| 90.21 | 2706 | whoosh | 8.4 | sure? | on the word only (no measured change) | - | - |
| 90.48 | 2714 | whoosh up | 8.4 | Type | on the word only (no measured change) | - | - |
| 90.63 | 2719 | hit | 10.1 | Type | on the word only (no measured change) | - | - |
| 90.73 | 2722 | whoosh | 10.2 | Type | on the word only (no measured change) | - | - |
| 90.93 | 2728 | hit | 13.0 | both | on the word only (no measured change) | - | - |
| 91.03 | 2731 | whoosh | 12.5 | names | on the word only (no measured change) | - | - |
| 91.18 | 2735 | whoosh | 11.7 | names | on the word only (no measured change) | - | - |
| 91.51 | 2745 | hit | 9.4 | the | on the word only (no measured change) | - | - |
| 91.68 | 2750 | whoosh | 8.6 | word | on the word only (no measured change) | - | - |
| 91.99 | 2760 | whoosh | 7.7 | benchmark | on the word only (no measured change) | - | - |
| 92.26 | 2768 | click | 10.8 | next | on the word only (no measured change) | - | - |
| 92.35 | 2770 | click | 13.9 | next | entrance / small change | content change (look) | - |
| 92.55 | 2776 | click | 6.3 | to | entrance / small change | content change (look) | - |
| 92.86 | 2786 | tick | 3.7 | Numbers | entrance / small change | content change (look) | - |
| 93.02 | 2791 | click | 13.1 | Numbers | entrance / small change | content change (look) | - |
| 93.35 | 2800 | click | 19.6 | Numbers | on the word only (no measured change) | - | - |
| 94.1 | 2823 | click | 11.5 | For | entrance / small change | horizontal move -27px@180w (whip/slide) | - |
| 103.08 | 3092 | click | 19.6 | all | on the word only (no measured change) | - | - |
| 103.46 | 3104 | pop | -2.3 | difference. | on the word only (no measured change) | - | - |
| 110.78 | 3323 | tick | 23.9 | work, | on the word only (no measured change) | - | - |
| 112.27 | 3368 | ding | 3.1 | 5 | entrance / small change | content change (look) | - |

Placement rules this reel follows (counted):
1. Effects go on words, not on changes: 60 of 80 hits land on a word with no measured change; 20 on a small change; 0 on a big change (sound-map.md, counted from the table).
2. Hook is nearly silent on effects: the first effect is at 4.33 s (one pop on "…"); then 9.22-12.65 s has 6 hits on "…", "…", "…", "…".
3. The longest gap between hits is 8.98 s (see sound-map.md for the exact pair).
4. Effects are sparse on the spec cards: the letter sequence (54-69 s) carries hits only where a letter word is said ("…", "…").
5. The bed drops by 14 dB on "…" (58.7 s) and 16 dB on "…" (93.2 s), so the big words in the test segment sit on a quieter bed.

## Signature moments
1. The two laptop cards with bar counters that tick up while the claim is said.
2. The "…" name card that splits the name into words, one part lit at a time.
3. The letter-by-letter spec cards ([label]) with a table that highlights the part being explained.
4. The die render with the kitchen analogy and the blur into dark slabs for the thumbnail-size claim.
5. The closing two-laptop return with the 5 times faster line.

## What to copy (mechanics only)
- A two-card open: the claim sits on two comparable objects, and their numbers build while the claim is said.
- A name card that splits into parts and lights one part per phrase (for any product name or code).
- Spec cards for a list of codes: one card per code, the explained part highlighted in a table.
- A quick-test segment that ends on a caveat, then returns to the opening cards for the verdict.
- Effects on the words that name a part or a result, not on each card change.

## What not to copy
- Their characters (the cartoon host and its design), their die renders and product images (brand-owned images), their numbers and claims, their processor names and their test verdict, their tool credit line in the description.
- Their script's specific steps and words.

## Dimension check
| Dimension | Status |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured (measured 0-7.5 s; cover by eye: two laptop cards with bars; the pattern interrupt is the crown and the bar build, first measured change at 7.5 s) |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured (whips 3, one vertical slide, one zoom x0.85; no shake, ramp, reverse or zoom-through) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured (hard cuts, whips, flashes, one blur-fade on the die; the others absent, looked on strips) |
| Layout (zones, split, PiP, grid, depth, 3D, safe areas) | captured (zones estimated by eye; two-up laptop cards in the hook, then full-frame cards; 3D die renders; safe area not checked) |
| Type (kinetic, label pops, tickers, progress, highlight, stickers) | captured (word captions, boxed key word, bar counters, name cards, spec table highlight; no sticker seen) |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only (not in this entry) |
| Elements (components, characters, mascots, props, icons) | captured (host, two laptops, die renders, crown and chip icons, spec cards, timeline, bar charts) |
| Rhythm (new thing every N s, cuts on beats or words, silences) | captured (picture moments 18.1 per 10 s; median gap 0.43 s; cuts on words; one 0.3 s voice gap; no beat grid) |
| Sound (music, effects, voice pace and energy) | captured (bed 20 dB under the voice, present 73%; 80 hits; about 206 words a minute; voice machine-tagged as synthetic) |
| Story (script shape, CTA, loop, branding, description, numbers) | captured (claim, correction, name decode, kitchen analogy, specs, brands, quick test with three checks, caveat, verdict, follow line; description: one line, tool credit, follow line; no hashtags) |

## Seen on the slow pass
The 2 fps sheet and the strips agree on the card build: the two-laptop open, the die zoom-in ("…", 22-28 s on the strips), the core-grid cards, and the spec-letter cards in a row. Nothing new beyond the strips was recorded (the slow pass was not read for every second).

## Not captured / uncertain
- Views 6.3M (grid, 2026-12-10, read by eye on the grid), not checked against the page.
- Likes 237,339 and comments 823: Instagram API numbers via yt-dlp, not read off the page. Sends and shares: not captured.
- The look is code and template render (rea-video review: 100%, after the review merge); the review also found a UI screenshot (13.3 s) and a screen recording (4.8 s) in the mix. The machine read is by eye; not confirmed.
- Machine-heard kinds for all 80 hits are guesses; nobody has listened to them (sfx-hits.mp3 and music-stem.mp3 are in measure/).
- Tempo: not measured (measure [label], earshot [label], rea-video [label], no steady beat grid).
- Voice: synthetic by the machine tag only; not confirmed.
- The three laptop percentage counters and the crown placements are read off the 1 fps sheet, estimated.
- Caption and label placements: estimated by eye from the sheets; no pixel measurement of the caption font size.
- The Whisper timings in measure/words.json are the source of truth for words (the rea-video transcript was not used as the source).
- check.py and measure.py agree on the burst count here; the 2.97 s longest gap and the 8.98 s longest effect gap are measured, not checked by ear.
- Not checked: Instagram UI safe areas; the description on a phone (what shows before "…").
