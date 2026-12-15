# Style entry: speedy_devv, reel DfzVd7dMpGl
Same creator as `speedy_devv-DeSTTeiJCTb` and `speedy_devv-DeRhrhdMuTh` (same host and caption system). This entry records what this reel adds: a 3D-object explainer with bar-number cards, a camera that travels through a rendered board, and the most effect hits of the three.

## In one line
[label] s comparison explainer: two laptops with bar numbers, then a camera travels into a rendered board to show that the chip's memory is shared, not copied, with word-synced captions, a host in the bottom third, and a follow CTA with no keyword.

## Numbers (measured)
- Length 62.73 s, 1882 frames, 1080x1920, 30 fps.
- Motion above 6 levels (check.py): 7.6%. Above 20: 3.6%. Above 40: 1.9%.
- Bursts 22 (one every 2.85 s). Big changes 2 (check.py; median 16 frames). Quiet frames 49% (check.py; measure.md 48.9%).
- Hard cut: 1 at 37.6 s (2 frames, peak 29%; a quick card change, by eye). No 1-frame cut above 20%.
- Zoom and whip moves: whip-slide at 15.1 s (24 frames, -64 px), whip at 35.1 s (57 frames, -46 px, peak 27%), zoom 1.04 at 39.3 s (10 frames), zoom 1.08 at 5.5 s (4 frames).
- Voice: active 85% of the reel, active level -16.3 dB (mean -17.0 dB). 219 timed words over 61.8 s, 212 words a minute (words.json).
- Music stem: active 64% of the reel at -36.5 dB; mean -38.4 dB. A low bed under the voice (about 20 dB under the voice where it plays, by measure). Its level is 2 drops only (see Sound). Tempo: rea-video [label] (strength 9.2), earshot [label]; the two disagree.
- Effect hits kept by sfx_profile: 41 (39.2 a minute): tick 16, click 10, pop 9, whoosh 2, whoosh down 1, hit 1, thud 1, ding 1. First at 0.93 s. Median gap 0.84 s; longest 10.67 s.
- Mix: integrated -[label], true peak -1.1 dBTP, mean -17.0 dB, peak -1.4 dB.
- Base reference (second line of check.txt): bursts 29 every 3.11 s, big changes 9 (median 1 frame), quiet 83%, motion above 6 at 2.7%, above 20 at 1.2%.

## Layout zones (1080x1920, estimated from sheet.jpg and strips; by eye)
- Caption band: top centre, about y 200-320, one or two lines, one key word boxed.
- Stage: y about 300-1300; two laptops and their bar cards, a rendered board with a chip in the middle, a gold memory disc near the bottom of the stage.
- Host: bottom third, about y 1300-1920, centred, pointing, hands together or raised; not lip-synced at this size.
- Laptop bar cards sit in the upper stage, each with its number; they move only on their own word.

## Colour and type (recorded, not taken)
Frame luma: the whole reel is dark (mean luma 25.6 by measure). Ground #000000 to #101010 (sampled); the board is deep blue (#103060, sampled) with a purple processor block and green graphics blocks (by eye); gold memory modules (by eye). Full record in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Position: top centre, one or two lines, fixed while the stage moves.
- Chunking: 1 to 5 words per chunk, changing on the clause; the chunk and its key word appear together.
- Build: words appear with the voice; said words stay full colour; the current word is inside a blue selection box with corner handles (C3 in captions-and-covers.md).
- Highlight: one key word per chunk ("…", "…", "…", "…", "…", "…", "…").
- Entrance: box and text together, no slide.

## Host
The same 2D cartoon man as the other speedy_devv reels: bottom third, red shirt, green visor. He points up, raises hands, shrugs and presses his hands together, in time with the caption. He is never the subject of a move.

## Beat map
| Time (s) | Job | On screen (from review_notes.json; by eye) |
|---|---|---|
| 0-5 | hook: the question | two laptops with bar numbers (24, 9, 60, 23, 100, 44); "…" |
| 5-12 | the normal computer | a laptop reveal, then a motherboard with processor, graphics, memory and courier arrows; "…" |
| 12-21 | three buildings | the processor as a purple block, the graphics card as a green cube, the memory as a gold module on a blue board; "…" |
| 21-30 | couriers and the highway | couriers run along a bus between the blocks; "…"; "…" |
| 30-38 | one chip | the M5 chip; "…"; "…" |
| 38-52 | the meeting table | a gold disc of unified memory with CPU and GPU sides; a document placed on it; "…" with red copy marks fading |
| 52-60 | what it runs | laptops with [label] and [label] bar cards; "…"; "…" |
| 60-63 | CTA | small chips and laptops; "…"; a follow card |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Bar numbers count on the word | 0-5, 52-60 | the bars and numbers change on the word that names them (by eye) | bar card (new piece) |
| Laptop reveal | 5-12 | laptop turns and fades into a logo card before the next card (by eye) | laptop 3D object (drawn object) |
| Zoom-through into the board | 12-21 | the camera pushes into the chip board in 22-26 frames (peak 25-32%, by measure) | zoom-through |
| Whip-slide | 15.1 | 24 frames, -64 px, horizontal (measured) | whip (existing) |
| Courier highway | 21-30 | 31 frames, peak 43%, -42 px horizontal, couriers move along the bus (measured peak; couriers by eye) | slide, particles (new) |
| Chip reveal, sharp | 30-38 | a chip pull-in and a small zoom 1.04 over 10 frames at 39.3 s (measured) | zoom punch |
| Whip, long | 35.1 | 57 frames, -46 px, peak 27% (measured): the longest move in the reel | whip (existing) |
| Red copy marks | 38-52 | red marks on the document fade out one by one (by eye) | fade marks (new piece) |
| Flash zoom | 5.5 | 4 frames, zoom 1.08 (measured) | zoom punch |

## Transitions
- The scene changes are moves inside one rendered space (zoom-through, whip, slide), not cuts; the biggest changes are 43% (25.4 s, 31 frames) and 35% (50.9 s, 2 frames, by measure).
- One short card change at 37.6 s (2 frames, peak 29%) between the board and the table; by eye, a quick cut.
- No colour flips, glitch, wipe, shatter or morph seen (by eye). Note: the earlier automatic verdict called most of the reel live or AI video (75%); by eye the frames are clean rendered objects, not footage. The merged verdict reads code/template (see Not captured).

## Pacing
- Picture events per 10 s (real-sfx): 3.19. Median gap 0.23 s. Longest gap 2.4 s. Mean loudness -17.3 dB.

## Sound
- Voice: one TTS voice, active 85%, -16.3 dB active. 212 words a minute (words.json).
- Effect hits: 41 kept (39.2 a minute): 38 of them land on a word with no measured picture change; 2 on an entrance or small change; 1 on a hard cut (measured). Kinds (rule of thumb from sfx_profile): tick 16, click 10, pop 9, whoosh 2, whoosh down 1, hit 1, thud 1, ding 1. Machine labels (earshot, top label per hit): wooden block hit 5, soft key release click 5, finger squeak 5, error buzz 4, scroll wheel tick 3, glass ting 3, chat message pop 2, squishy wet squelch 2. Machine tags only; not confirmed by ear.
- Voice silences of 0.3 s or more (sound_map.md, measured): six, each 0.3-0.35 s, after "…" (25.2), "…" (27.9), "…" (39.1), "…" (43.7), "…" (49.3), "…" (59.5). Effects inside those pauses are not counted here; see measure/sound-map.md.
- Music drops (measured): 24.5-25.4 s, 16.4 dB, at "…"; 33.0-33.5 s, 17.3 dB, at "…". No swells of 6 dB or more.
- Music bed: a low bed under the voice for 64% of the reel (-36.5 dB active), with two dips on a word. rea-video's tempo ([label]) and earshot's ([label]) disagree; no steady beat grid claimed.
- Loudness -[label], true peak -1.1 dBTP (earshot, measured).

## Sound map (one row per effect hit; from measure/sound-map.md, not confirmed by ear; first 10 shown, full list in measure/sound-map.md)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 0.93 | 28 | tick | 8.7 | Mac | word only | no |
| 1.15 | 34 | click | 18.5 | only | word only | no |
| 1.37 | 41 | tick | 7.9 | 16 | word only (the [label] number) | no |
| 2.23 | 67 | click | 18.2 | of | word only | no |
| 3.26 | 98 | tick | 13.1 | humiliate | word only | no |
| 3.53 | 106 | pop | 7.7 | PC | word only | no |
| 3.88 | 116 | tick | 5.5 | with | word only | no |
| 4.33 | 130 | click | 10.4 | as | word only | no |
| 4.61 | 138 | click | 13.0 | To | word only | no |
| 7.01 | 210 | click | 7.8 | works. | word only | no |
Remaining 31 hits: see measure/sound-map.md. Hard cut hit: one (37.6 s, the card change). Big changes with a hit within 0.25 s: 1 of 2.
Placement rules this reel follows (measured, counts as stated): (1) a tick or click on almost every number or key word (38 of 41 hits on a word with no picture change); (2) six 0.3-0.35 s voice pauses after clause ends; (3) music dips 16-17 dB on the words "…" and "…" (two dips, measured). Any rule beyond these needs an ear check.

## Heard by earshot (machine listening, not by ear)
- Integrated -[label], true peak -1.1 dBTP; a voice-led mix with a quiet bed.
- The effect palette (machine labels above) is small UI sound: clicks, ticks and a glass ting, plus two soft pops on the chat beat.
- Tempo estimates disagree (82 vs [label]); not a steady bed.

## Signature moments
1. The bar cards on the opening (0-5 s): two laptops with numbers that change on the word that names them.
2. The camera zoom into the board (12-21 s) and the long whip (35 s, 57 frames).
3. The meeting table with red copy marks fading (38-52 s): zero copies, zero couriers.

## What to copy (mechanics only)
- A number on a card that changes on the word that names it (the bar race on the opening).
- A camera that travels through one rendered space instead of cutting between scenes.
- A tick or click on the key number and key noun, nothing on the scene changes.
- A long whip to hold the eye through a long explanation, then a short slide.
- A follow CTA with no keyword at the end (the reel closes on its opening picture).

## What not to copy
- The laptop models and the chip's brand marks (their product art).
- The cartoon host, his face and clothes (his character).
- The specific numbers on the bar cards (their claims; ours must be sourced).
- The blue board, gold memory and purple and green blocks (his colours).

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, first frame, pattern interrupt) | captured: two laptops with numbers, a question caption; no pattern interrupt beyond the numbers |
| Camera (push, pull, pan, whip, shake, ramps, freeze, stutter, reverse, zoom-through) | captured: zoom-through, whips, zoom 1.04-1.08; no shake or reverse seen |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured: moves inside one space, one short card change; no glitch or flash seen |
| Layout (zones, split, PiP, grids, depth, 3D, safe areas) | captured: caption top, stage middle, host bottom third; 3D board and laptops |
| Type (kinetic type, label pops, tickers, progress bars, highlights, stickers) | captured: selection-box highlight; numbers that count on the word |
| Look (grade, glow, grain, vignette, texture, outline) | captured: dark, a glow on the board; no grain seen |
| Elements (recurring components, characters, mascots, props, icons) | captured: laptops, chips, memory discs, couriers; the host |
| Rhythm (new thing every N s, cuts on beats or words, breathing room, silences) | captured: a burst every 2.85 s; six voice pauses; 38 of 41 effects on words |
| Sound (music, effects, voice pace and energy) | captured: a low bed with two dips, 41 small effects, voice 85% |
| Story (script shape, CTA, loop, branding, description, numbers) | captured: the question, the comparison, the analogy, the change, the payoff, what it runs, the follow CTA; description read in source.md |

## Seen on the slow pass
The 1 fps sheet and both strips were read; the 2 fps sheet was not separately read for this entry.

## Not captured / uncertain
- Likes 39,365 and comments 370 from yt-dlp. Views 931K from the grid read 2026-12-10, not measured.
- The rea-video verdict is not a reliable split for this reel. review_fill.py gives every shot the same default label (made=code_render, 0.85), so the merged verdict "…" is the script's default plus the tool's evidence. By eye the shots are rendered 3D objects, not footage and not visibly AI video; the earlier automatic read (AI video 75%) was not borne out by the frames. Treat the production label as unresolved.
- Effect kinds are estimates (rule of thumb and machine labels); nobody listened to the hits.
- The bar-card numbers and the laptop claims are as shown on screen; not checked against any source.
- The courier and couriers' position were read by eye; the moves are measured only at their peaks.
