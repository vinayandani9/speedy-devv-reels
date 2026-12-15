# Style entry: speedy_devv, reel DgSLa9rh9Y3
Built 2026-12-11 from the saved reel (92.4 s, 1080x1920, 30 fps in the measure, 60 fps in earshot) with rea-video and measure.py. Raw capture: source.md. Full look (background, type, palette, character) is in look.md, not here.
Same creator as DfwtI-Vs8NB, DeyusrQMOmi, DeW3kuNM2v5 and DeZ-ddqMWFE: same house style (3D explainer, cartoon host, counters, word captions). This reel adds a music bed, a longer runtime and a bigger share of CG aerial scenes.

## In one line
[label]-second news-style explainer: a cartoon host in the lower frame reacts while a 3D-rendered aerial scene, counters, scale charts and globe shots carry each claim, with word-by-word captions, a soft music bed under the voice, and effects that sit on words rather than on cuts.

## Numbers (measured)
- Length 92.4 s; 2,772 frames at 30 fps (measure.py). Motion above 6 levels: 8.9% of frames (measure.py). check.py against the same base reference: 6.3% of frames above 6, versus 2.7% for the base (a bigger gap than DfwtI's 8.4% against the same base).
- Bursts (check.py): 53, one every 3.49 s (base: 29, every 3.11 s). Big changes: 8, median 15 frames (base: 9, median 1). Quiet frames: 68% (base 83%). measure.py counts 39 bursts (every 2.37 s), 12 big changes and 56% quiet: the two detectors differ, so only the check.py line is a like-for-like comparison with the base.
- Changes by kind (measure.md table, 39 rows): content changes that land on a card, counter or label, 1 to 17 frames: about 30 rows; whips (horizontal slide, 42 px, 11 frames at 25.8 s; 33 px at 4.8 s, 47 frames with a bright flash); zoom punches 2 (x0.96 at 3.03 s, 29 frames; x1.04 at 54.2 s, 11 frames) and one push with zoom x0.92 (vertical 43 px at 49.2 s, 8 frames); bright flashes 2 (4.8 s, 9.2 s, the second with a -105, -70 px jump); dip to dark 1 (62.2 s, 17 frames, peak 68%); one-frame changes 2 (11.27 s, 72.3 s).
- Words: 318 (Whisper timings in measure/words.json), about 207 a minute over 92.4 s. Voice active 89% of the reel, mean -16.9 dB, active -16.4 dB (vocals stem).
- Effects: 101 hits, 65.6 a minute; active 12% of the reel, active level -25.9 dB. Median gap 0.53 s; longest 4.86 s (14.12 to 18.98 s, the counter section). First hit at 0.92 s. Hits on a visual change: 0.14 (4 of 13 big changes have a hit within 0.25 s).
- Music stem: active 50% of the reel, mean -35.5 dB, active -32.6 dB, level per 5 s from -32 to -47 dB; music sits 16.2 dB under the voice (measured). Measured as a soft bed (see Sound).
- Mix: mean -16.8 dB, peak -1.9 dBFS (measure.py). earshot: -[label] integrated, true peak -1.5 dBTP, [label].
- Silences: earshot finds 0.3 to 0.4 s drops at 16.5, 39.5 and 71.75 s; measured voice gaps of 0.3 s or more at 4.65, 39.5, 44.65, 63.0 and 81.65 s (see Sound map).

## Layout zones (1080x1920, by eye from the 1 fps sheet, about +/- 50 px)
- Caption band, y about 300-420: word chunks of 1 to 3 words, centred, one line at a time (estimated).
- Stage, y about 430-1400: the aerial scene, counters, scale charts, globe and rocket shots. The stage is full-frame behind the host in most shots.
- Host, y about 1450-1920: a cartoon figure in the lower third, in most frames from 0 to 92 s, gesturing; full-frame scenes sit behind it.
- Top labels (none seen): the reel uses no top status band; labels sit in the caption band or on the counter card.
- Instagram UI safe areas: not checked.

## Colour and type (recorded for the record only)
Dusk sky in purple and orange over a dark-navy night set, dark green ground, white captions with a boxed key word, gold counter numerals. Sampled colours and the type face are in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Word-by-word build on the voice: words.json gives each start and end (318 words, 0.1 to 0.9 s each). Words line up within about 50 ms of the spoken word.
- Chunks of 1 to 3 words, centred in the caption band, replaced at the phrase end. Numbers are shown on counter cards, not as captions ("…", "…").
- The key word sits in a box (the box's look is in look.md); the rest is plain white (estimated, by eye).
- Captions are sentence case, with a few capitals on labels ([label]-like labels on cards).

## Host
- A cartoon 3D figure, a man in a red shirt with green visor glasses, on a fixed camera in the lower third. Mostly a medium shot, cut in front of the scene.
- Moves: hands out, pointing up, shrugging, hands on head (on "…", "…", "…"), a thumbs-up on "…", hands on the sides on "…" and "…". Head movement and mouth movement by eye only; no lip-sync tool was run.
- Present in nearly every frame of the 1 fps sheet, including all counter and chart shots. "…" is not the answer.

## Beat map
| Time (s) | Job | On screen | from word timings + 1 fps sheet |
|---|---|---|---|
| 0.0-4.1 | hook claim | aerial of the site, caption "…" | measured change at 0.0 and 0.73 s; hook words in measure/words.json |
| 4.1-8.4 | the craziest part isn't the size; look closely | close-up of the building, TERAFAB sign shots, the host points | measured flash and whip at 4.8 s |
| 8.4-11.4 | the Texas location; nobody realizes | Texas map with lights, then a dark ground shot with the caption "…" | measured flash at 9.17 s (zoom x1.08) |
| 11.4-14.6 | the floor space counter | floor-plan counter "…" | content change at 11.27 s (1 frame), 11.47 s |
| 14.6-18.4 | scale comparisons | counters "…", "…" | content change at 14.7 s, 15.2 s, 16.6 s, 18.2 s |
| 18.4-22.2 | cost | "…" counter over the site | content change at 18.5 s (7 frames) |
| 22.2-26.1 | why, because he has no choice | question mark icon, factory shot | whip at 25.8 s (11 frames) |
| 26.1-30.3 | chip buyers | shopping carts with SOLD OUT cards | content change at 25.2 s, 29.3 s |
| 30.3-40.0 | the scale problem | bar tower charts: [label]% of what he needs | content change at 29.9 s, 34.3 s |
| 40.0-45.4 | not a whim; the only way | rendered site, lightning beam | content change at 39.8 s (whip -24 px) |
| 45.4-50.1 | chips are for the humanoid robot | the robot figure on the site | content change at 45.0 s, 46.2 s |
| 50.1-56.0 | billion robots; three quarters in orbit | "…" counter, 73 to 75% ring gauge, rocket launch | content change at 49.2 s (push, zoom x0.92) |
| 56.0-63.6 | orbit, sun, solar panel up to five times | satellite and sun, the five-times energy bar | zoom x1.04 at 54.2 s, content change at 58.4 s, dip to dark at 62.2 s |
| 63.6-69.6 | all in one place | site with design, lithography, memory, packaging, testing rings; world map | content change at 68.6 s |
| 69.6-81.0 | the plan: 50 times more computing | Earth from space, the globe rotating | content change at 72.3 s, 81.2 s |
| 81.0-92.4 | the catch; the closing question | host close-up, "…" | content change at 82.6 s, 84.7 s, 85.0 s, 86.4 s |

## Hook (first 0-5 s)
Measured from `measure/words.json` (word start-end, seconds) and the measure.md change table (30 fps frames). What is on screen per word is by eye (1 fps sheet and strips), marked estimated where noted.

| word | start-end (s) | on screen |
|---|---|---|
| word 1 | 0.00-0.20 | aerial of the site; caption "…" top third; measured change at 0.00 s (16 frames) |
| word 2 | 0.20-0.50 | caption "…" |
| word 3 | 0.50-0.80 | "…" |
| word 4 | 0.80-1.20 | "…" |
| word 5 | 1.20-1.80 | "…"; the stacked-layers diagram (design, lithography, memory, packaging, testing) starts by 2 s (estimated) |
| word 6 | 1.80-2.90 | "…"; layers diagram |
| word 7 | 2.90-3.60 | measured zoom x0.96 at 3.03 s (29 frames, flash 6), the layers diagram gives way to the site; caption "…" |
| word 8 | 3.60-4.10 | "…"; measured whip -33 px and flash 18.7 at 4.80 s (47 frames) |

Moves and cuts, 0-5 s (frame counts at 30 fps, from measure.md):
1. 0.00 (frame 0, 16 frames): content change, look only; the host and the site.
2. 0.73 (frame 22, 17 frames): content change, look, vertical shift of 28 px.
3. 2.27 (frame 68, 14 frames): content change, look.
4. 3.03 (frame 91, 29 frames): zoom x0.96 with a 6-level flash.
5. 4.80 (frame 144, 47 frames): flash to bright (18.7), horizontal move -33 px, peak motion 59%.

Pattern: the hook is a claim and a comparison on a 3D aerial, with a host in the corner; the first effect hit comes at 0.92 s, so the first second is voice and picture only.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Aerial push-in | 0-4, 49, 54 | camera push into the site and a zoom-in on the counter card (x1.04 over 11 frames at 54.2 s) | camera |
| Horizontal whip | 4.8, 25.8, 39.8 | -33 px (47 frames with the flash), -42 px (11 frames), -24 px (2 to 3 frames) |  §6 whip |
| Bright flash | 4.8, 9.17 | 18.7 and 22.7 flash levels; the second with a -105, -70 px jump and zoom x1.08 | transition, §7 flash |
| Counter tick | 11.5-12.5 ("…"), 41-46 ("…" counter from 23 to 7,625), 46-52 (the 25 to 75% gauge) | number counts up over 0.2 to 0.9 s; the gauge ticks through 25, 43, 67, 71, 74, 75 (estimated from the strips) | counter, `components.md` |
| Ring gauge | about 46-53 (estimated from the strips) | a yellow ring fills from 25% to 75% in steps | `components.md` ring gauge (new piece if not in the kit) |
| Scale chart | 28-40 | a tower grows from [label] to [label] (one terawatt), and "…" on a short stub | chart (estimated kit piece: bar with label) |
| Shopping-cart cards | 26-30 | cart cards [label] stack; each goes SOLD OUT in turn | card stack (new piece) |
| Globe, orbit, rocket | 55-86 | rocket launch with a plume, then a globe from space that rotates; satellites in orbit | 3D scene (no kit piece) |
| Zoom punch | 3.03 (x0.96, 29 frames), 54.2 (x1.04, 11 frames), 49.2 (x0.92 with push, 8 frames) | camera punch on the claim | camera |
| Dip to dark | 62.2 | 17 frames, peak 68%, the scene dims and returns | transition, §7 dip |

## Transitions
- One-frame content changes: 11.27 s, 72.3 s (hard cuts).
- Whips: 4.80 (-33 px), 25.80 (-42 px), 39.80 (-24 px).
- Flashes: 4.80 (18.7), 9.17 (22.7), 3.03 (6.0; with the zoom).
- Dip to dark: 62.2 s (17 frames, 68% peak).
- Push with zoom x0.92: 49.2 s (vertical -43 px, 8 frames).
- Look-only content changes (1 to 17 frames): the rest (about 30 rows).
- No glitch, wipe, shatter, morph or blur seen in the measurements; checked by eye on strips-0 and strips-1.

## Pacing
- Picture moments (find_moments.py --fine --max 0): 162 moments, 17.7 per 10 s. Median gap 0.45 s, 90th-percentile gap 1.17 s, longest 2.08 s (74.8-76.9 s, the "…" line). First moment 0.20 s; moments in the first 2 s: 3.
- Measure.py bursts: one every 2.37 s; check.py: one every 3.49 s (detectors differ, see Numbers).

|---|---|---|
| picture moments (count / 10 s) | 162 (17.7 / 10 s) | 191 (21.9 / 10 s) |
| median gap between picture moments | 0.45 s | 0.40 s |
| 90th-percentile gap | 1.17 s | 0.83 s |
| longest gap | 2.08 s (74.8-76.9 s) | 1.03 s |
| first moment | 0.20 s | 0.03 s |
| moments in the first 2 s | 3 | 5 |



## Sound
- Voice: one voice-over, the host reads the lines; earshot tags the voice as "…" and "…" (machine-heard, not confirmed by ear). Voice active 89% of the reel, active level -16.4 dB. About 207 words a minute (Whisper timings).
- Effects: 101 hits kept, 65.6 a minute; kinds are rule-of-thumb guesses from measure/sfx.md: tick 25, click 23, pop 19, hit 17, whoosh 10, whoosh down 4, whoosh up 2, thud 1. Lengths 25 ms to 0.7 s, median gap 0.53 s; levels under the voice 1.6 to 36 dB (rough, from sfx.md). First hit at 0.92 s.
- Music: a soft bed, present for about half the reel (stem active 50%; active level -32.6 dB; 16.2 dB under the voice). Level per 5 s from -32 to -47 dB, the lowest at 55-60 s. measure.py's tempo of [label] (strength 6.7) and earshot's [label] disagree and earshot finds no steady beat grid (pulse clarity 0.04 < 0.15): tempo not measured. earshot's section tags: 0 to 33.8 s "…" and 33.8 to 92.4 s "…" with a vocal chop tag (machine tags, low trust).
- Swells: none of 6 dB or more. Drops: one at 24.4 to 25.1 s, 13.7 dB under, on "…" (measure: music drop, a single one).
- Voice silences of 0.3 s or more (measured): 4.65-4.95 s (after "…"), 39.5-39.8 s (after "…"), 44.65-45.0 s (after "…"; effect at 44.68), 63.0-63.3 s (after "…"), 81.65-81.95 s (after "…"; effect at 81.9). earshot also finds dips at 16.5, 39.5 and 71.75 s.

## Sound map (one row per effect hit; the kinds are rule-of-thumb guesses from measure/sfx.md; nobody has listened yet)
Columns as in measure/sound-map.md: t, frame, kind (guess), level under the voice (dB), the word said, the moment (measured), the measured change, the beat (reviewer, if any). The full profile of each hit (length, brightness, noisiness, on-change flag) is in measure/sfx.md.

| t (s) | frame | kind | level under the voice (dB) | word | moment | measured change | beat (reviewer) |
|---|---|---|---|---|---|---|---|
| 0.92 | 28 | pop | 6.8 | to | entrance / small change | content change (look) | - |
| 1.08 | 32 | tick | 8.8 | build | on the word only (no measured change) | - | - |
| 1.17 | 35 | hit | 6.9 | build | on the word only (no measured change) | - | - |
| 2.57 | 77 | tick | 13.9 | history, | on the word only (no measured change) | - | - |
| 6.65 | 200 | hit | 22.7 | Elon | on the word only (no measured change) | - | - |
| 7.35 | 220 | click | 7.5 | Musk's | on the word only (no measured change) | - | - |
| 7.63 | 229 | hit | 5.2 | future | on the word only (no measured change) | - | - |
| 8.8 | 264 | tick | 4.7 | Texas. | on the word only (no measured change) | - | - |
| 9.7 | 291 | tick | 3.7 | realizes | on the word only (no measured change) | - | - |
| 10.18 | 305 | tick | 27.2 | what's | on the word only (no measured change) | - | - |
| 10.33 | 310 | whoosh down | 7.7 | what's | on the word only (no measured change) | - | - |
| 10.6 | 318 | click | 26.3 | prepared | on the word only (no measured change) | - | - |
| 11.05 | 332 | click | 4.1 | out | entrance / small change | content change (look) | - |
| 11.5 | 345 | whoosh up | 9.9 | 100 | big change | content change (look) | - |
| 11.91 | 357 | tick | 11.2 | million | on the word only (no measured change) | - | - |
| 12.03 | 361 | tick | 10.0 | million | on the word only (no measured change) | - | - |
| 12.13 | 364 | tick | 9.6 | million | on the word only (no measured change) | - | - |
| 12.25 | 368 | tick | 12.2 | million | on the word only (no measured change) | - | - |
| 12.35 | 370 | tick | 9.8 | million | on the word only (no measured change) | - | - |
| 12.48 | 374 | pop | 8.6 | square | on the word only (no measured change) | - | - |
| 12.68 | 380 | hit | 12.5 | square | on the word only (no measured change) | - | - |
| 14.12 | 424 | pop | 5.4 | it's | on the word only (no measured change) | - | - |
| 18.98 | 569 | tick | 10.5 | first | on the word only (no measured change) | - | - |
| 19.92 | 598 | tick | 4.5 | budgeted | on the word only (no measured change) | - | - |
| 20.03 | 601 | hit | 5.1 | budgeted | on the word only (no measured change) | - | - |
| 20.2 | 606 | hit | 4.5 | budgeted | on the word only (no measured change) | - | - |
| 20.68 | 620 | click | 5.1 | .8 | on the word only (no measured change) | - | - |
| 20.94 | 628 | click | 5.1 | .8 | on the word only (no measured change) | - | - |
| 21.35 | 640 | click | 7.2 | .8 | on the word only (no measured change) | - | - |
| 21.83 | 655 | hit | 9.8 | (gap after "…") | on the word only (no measured change) | - | - |
| 22.66 | 680 | click | 14.2 | Why | on the word only (no measured change) | - | - |
| 25.33 | 760 | whoosh up | 12.7 | no | entrance / small change | content change (look) | - |
| 26.16 | 785 | tick | 15.6 | He's | on the word only (no measured change) | - | - |
| 26.3 | 789 | tick | 26.9 | promised | on the word only (no measured change) | - | - |
| 29.22 | 877 | pop | 0.2 | Micron | entrance / small change | content change (look) | - |
| 29.37 | 881 | pop | 1.5 | can | entrance / small change | content change (look) | - |
| 29.5 | 885 | thud | -1.5 | make. | entrance / small change | content change (look) | - |
| 30.03 | 901 | pop | 25.1 | Except, | big change | content change (look) | - |
| 31.99 | 960 | click | 18.5 | makes | on the word only (no measured change) | - | - |
| 32.98 | 989 | whoosh | 7.9 | gigawatts | on the word only (no measured change) | - | - |
| 33.54 | 1006 | whoosh | 11.9 | a | on the word only (no measured change) | - | - |
| 34.18 | 1025 | whoosh down | 10.9 | He | entrance / small change | content change (look) | - |
| 34.41 | 1032 | tick | 18.9 | wants | entrance / small change | content change (look) | - |
| 34.6 | 1038 | pop | 15.3 | 1 | on the word only (no measured change) | - | - |
| 35.45 | 1064 | tick | 3.1 | One | on the word only (no measured change) | - | - |
| 39.88 | 1196 | pop | 9.0 | So | entrance / small change | content change (look) | - |
| 40.89 | 1227 | pop | 4.9 | isn't | on the word only (no measured change) | - | - |
| 41.46 | 1244 | pop | 2.1 | crush | on the word only (no measured change) | - | - |
| 43.31 | 1299 | pop | 10.2 | only | on the word only (no measured change) | - | - |
| 43.43 | 1303 | pop | 5.5 | only | on the word only (no measured change) | - | - |
| 43.71 | 1311 | click | 9.3 | to | on the word only (no measured change) | - | - |
| 44.24 | 1327 | click | 5.1 | projects | on the word only (no measured change) | - | - |
| 44.47 | 1334 | click | 7.7 | alive. | on the word only (no measured change) | - | - |
| 44.68 | 1340 | click | 2.9 | And | on the word only (no measured change) | - | - |
| 46.67 | 1400 | click | 12.6 | These | on the word only (no measured change) | - | - |
| 48.17 | 1445 | hit | 20.8 | his | on the word only (no measured change) | - | - |
| 49.45 | 1484 | click | 13.8 | talks | big change | vertical move -43px@320h (push/slide), zoom x0.92 (punch/zoom-through) | - |
| 49.92 | 1498 | pop | 0.9 | a | on the word only (no measured change) | - | - |
| 51.33 | 1540 | hit | 10.9 | But | big change | content change (look) | - |
| 53.58 | 1607 | click | 13.0 | on | on the word only (no measured change) | - | - |
| 53.93 | 1618 | whoosh | 6.7 | Earth. | on the word only (no measured change) | - | - |
| 55.95 | 1678 | pop | 7.3 | centers | on the word only (no measured change) | - | - |
| 56.11 | 1683 | tick | 7.8 | centers | on the word only (no measured change) | - | - |
| 57.22 | 1717 | hit | 13.2 | Up | on the word only (no measured change) | - | - |
| 60.83 | 1825 | click | 16.9 | panel | on the word only (no measured change) | - | - |
| 61.65 | 1850 | hit | 10.3 | five | on the word only (no measured change) | - | - |
| 65.2 | 1956 | hit | 5.2 | Design, | on the word only (no measured change) | - | - |
| 65.73 | 1972 | pop | 7.5 | lithography, | on the word only (no measured change) | - | - |
| 67.03 | 2011 | tick | 9.7 | packaging, | on the word only (no measured change) | - | - |
| 67.58 | 2027 | tick | 13.0 | testing. | on the word only (no measured change) | - | - |
| 68.12 | 2044 | pop | 1.1 | Musk | on the word only (no measured change) | - | - |
| 68.96 | 2069 | pop | 9.5 | that | on the word only (no measured change) | - | - |
| 69.17 | 2075 | tick | 8.4 | exists | on the word only (no measured change) | - | - |
| 70.98 | 2129 | tick | 6.8 | already | on the word only (no measured change) | - | - |
| 72.4 | 2172 | click | 10.9 | the | entrance / small change | content change (look) | - |
| 72.87 | 2186 | hit | 4.3 | Build | on the word only (no measured change) | - | - |
| 73.53 | 2206 | whoosh | 8.4 | biggest | on the word only (no measured change) | - | - |
| 73.77 | 2213 | hit | 6.8 | building | on the word only (no measured change) | - | - |
| 73.96 | 2219 | click | 8.3 | in | on the word only (no measured change) | - | - |
| 74.59 | 2238 | hit | 4.1 | to | on the word only (no measured change) | - | - |
| 76.5 | 2295 | tick | 6.2 | than | on the word only (no measured change) | - | - |
| 78.11 | 2343 | tick | 3.1 | To | on the word only (no measured change) | - | - |
| 79.87 | 2396 | pop | 1.4 | To | on the word only (no measured change) | - | - |
| 81.9 | 2457 | click | 7.2 | The | on the word only (no measured change) | - | - |
| 82.02 | 2461 | click | 4.9 | The | on the word only (no measured change) | - | - |
| 83.72 | 2512 | whoosh | 9.7 | have | on the word only (no measured change) | - | - |
| 83.91 | 2517 | hit | 9.4 | never | on the word only (no measured change) | - | - |
| 84.05 | 2522 | whoosh down | 8.6 | made | on the word only (no measured change) | - | - |
| 85.03 | 2551 | click | 12.1 | people | entrance / small change | content change (look) | - |
| 85.51 | 2565 | whoosh | 7.7 | same | on the word only (no measured change) | - | - |
| 85.74 | 2572 | whoosh down | 5.3 | thing | on the word only (no measured change) | - | - |
| 87.23 | 2617 | pop | 4.9 | So | on the word only (no measured change) | - | - |
| 87.7 | 2631 | hit | 3.0 | what | on the word only (no measured change) | - | - |
| 88.24 | 2647 | whoosh | 2.1 | A | on the word only (no measured change) | - | - |
| 89.57 | 2687 | whoosh | -2.6 | the | on the word only (no measured change) | - | - |
| 89.94 | 2698 | tick | 0.9 | mistake | on the word only (no measured change) | - | - |
| 90.93 | 2728 | click | 7.4 | Tell | on the word only (no measured change) | - | - |
| 91.03 | 2731 | click | 14.5 | Tell | on the word only (no measured change) | - | - |
| 91.12 | 2734 | whoosh | 7.8 | Tell | on the word only (no measured change) | - | - |
| 91.4 | 2742 | whoosh | 11.8 | the | on the word only (no measured change) | - | - |
| 91.89 | 2757 | tick | 1.6 | (gap after "…") | on the word only (no measured change) | - | - |

Placement rules this reel follows (counted):
1. Effects go on words, not on changes: 86 of 101 hits land on a word with no measured visual change; 11 on a small change, 4 on a big change (sound-map.md).
2. Hook has effects from the first second: 3 hits in the first 2.6 s (0.92, 1.08, 1.17), all on "…" and "…", then nothing until 2.57 s; the first hit is the pop on the first gap word.
3. The counter section is the quietest stretch of effects: the longest gap between hits is 4.86 s (14.12-18.98 s, "…").
4. The densest run is the opening counter stack: 13 hits in 9.7-12.7 s, on "…", "…", "…" and "…" (five ticks on "…" in 0.4 s). The closing 8 s carry 14 hits on the closing words (84-92 s). The second-longest gap is 4.43 s (35.45-39.88 s, the scale-chart section).
5. Counter ticks get tick or click hits on the number word (11.9 to 12.5 s on "…" and "…").

## Signature moments
1. The aerial shot that pushes into the site on "…", with the host pointing.
2. The counter stack: "…", then the scale counters (x2.7 and x15) in a row.
3. The [label] to [label] tower chart with the "…" stub.
4. The 73 to 75% ring gauge as the three-quarters line ticks up.
5. The rocket launch and the orbit shot with the sun flare and the five-times energy bar.

## What to copy (mechanics only)
- A claim-first opening: the claim, then a look-closely reveal, then a number, all inside the first 12 s.
- Counters and scale comparisons: each number as a card on the same scene, ticking into place, with the comparison as the next card.
- Word captions in a top band with the key word boxed; numbers on cards, not as captions.
- Effects on the words that carry a number or a noun, not on the cut.
- The host as a constant gesture layer under the stage, with the claim shot above.
- The closing question as the last caption and a host close-up.

## What not to copy
- Their characters (the cartoon host and its red shirt and green visor), their set, their scenes (the Terafab site, the orbit, the robot), their colours, their type, their numbers and claims, the Musk and Optimus content, the tool credit line in the description.
- Their script's specific steps and words.

## Dimension check
| Dimension | Status |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured (measured frames 0-4.8 s; cover by eye: aerial shot; the pattern interrupt is the flash and whip at 4.8 s) |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured (whips 3, flashes 2, push with zoom 1, zoom punches 2; no shake, no ramp, no reverse; zoom-through not seen) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured (hard cut, whip, flash, dip to dark; the others absent, looked on strips) |
| Layout (zones, split, PiP, grid, depth, 3D, safe areas) | captured (zones estimated by eye; full-frame stage with the host in the lower third; 3D scene throughout; safe area not checked) |
| Type (kinetic, label pops, tickers, progress, highlight, stickers) | captured (word captions, boxed key word, counter tickers, the ring gauge, cart cards; no progress bar or sticker seen) |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only (not in this entry) |
| Elements (components, characters, mascots, props, icons) | captured (host, robot figure on the site, aerial site, rocket, globe, carts, counter cards) |
| Rhythm (new thing every N s, cuts on beats or words, silences) | captured (picture moments 17.7 per 10 s; median gap 0.45 s; cuts on words; 5 voice gaps of 0.3 s or more; no beat grid) |
| Sound (music, effects, voice pace and energy) | captured (soft bed 16 dB under the voice; 101 hits; about 207 words a minute; voice machine-tagged as synthetic) |
| Story (script shape, CTA, loop, branding, description, numbers) | captured (claim, scale, cost, plan, catch, closing question; description: question, a tool credit line, follow line; no hashtags) |

## Seen on the slow pass
The 2 fps sheet matches the strips: a counter appears on most cards, the globe and the rocket shots run one after another from 66 to 86 s, and the host appears in the counter shots too. Nothing new beyond the strips was recorded (the slow pass was not read for every second).

## Not captured / uncertain
- Views 7.3M (grid, 2026-12-10, read by eye on the grid; `Reels/010-speedy-devv-free-skill/top-reels.md`), not checked against the page.
- Likes 240,665 and comments 3,282: Instagram API numbers via yt-dlp, not read off the page. Sends and shares: not captured.
- The CG versus AI question for the aerial shots: the rea-video review says 3D render about 90%, AI video about 10% (inferred from the sheets, `breakdown/review_notes.json` and `breakdown/review_answers.json`). The inference is by eye, not confirmed. No VLM key ran; the answers are the agent's read.
- Machine-heard kinds for all 101 hits are guesses; nobody has listened to them (sfx-hits.mp3 and music-stem.mp3 are in measure/).
- Tempo: not measured (measure [label] vs earshot [label], no steady beat grid).
- Voice: synthetic by the machine tag only; not confirmed.
- Caption and label placements: estimated by eye from the sheets; no pixel measurement of the caption font size.
- The rea-video transcript has mis-hearings ("…", "…", "…", "…"); the Whisper timings in measure/words.json are the source of truth for words.
- The two detectors disagree on bursts and quiet share (check.py 53 bursts vs measure.py 39); both are reported, neither is taken as the true count.
- Not checked: Instagram UI safe areas; the description on a phone (what shows before "…").
