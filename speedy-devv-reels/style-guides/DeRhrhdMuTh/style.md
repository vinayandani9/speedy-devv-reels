# Style entry: speedy_devv, reel DeRhrhdMuTh
Same creator as `speedy_devv-DeSTTeiJCTb` and `speedy_devv-DfzVd7dMpGl` (same host, same caption system). This entry records what this reel adds.

## In one line
[label] s explainer that opens on a named person's launch-day record, explains why safety training is a habit and not a wall (tokens and next-word odds), and closes on three reasons and an agent-permission rule, with a follow CTA and no keyword.

## Numbers (measured)
- Length 149.0 s, 4470 frames, 1080x1920, 30 fps.
- Motion above 6 levels (check.py): 6.0%. Above 20: 3.4%. Above 40: 2.1%.
- Bursts 67 (one every 2.22 s). Big changes 19 (median 9 frames). Quiet frames 60% (check.py; measure.md 59.5%).
- Hard cut: 1 frame at 17.27 s (52% change). Most other big changes are pushes, zooms and colour flips (see Transitions).
- Voice: active 93% of the reel, active level -16.5 dB (mean -16.8 dB). Whisper word timing: 535 timed words over 149 s (words.json).
- Music stem: active 2% of the reel, active level -25.4 dB, mean -41.8 dB. No bed in practice.
- Effect hits kept by sfx_profile: 24 (9.7 a minute): pop 12, hit 11, tick 1. First at 13.47 s. Median gap between hits 0.62 s; longest 31.0 s (a stretch with no hit after 67 s, by measure).
- Mix: integrated -[label], true peak -0.3 dBTP, mean -16.8 dB, peak -0.3 dB.
- Base reference (second line of check.txt): bursts 29 every 3.11 s, big changes 9 (median 1 frame), quiet 83%, motion above 6 at 2.7%, above 20 at 1.2%.

## Layout zones (1080x1920, estimated from sheet.jpg and strips; by eye)
- Caption band: top centre, about y 200-320, one or two lines, one key word boxed.
- Stage: y about 300-1300, where the post cards, chat windows, tokenizer panels and 3D objects sit.
- Host: bottom third, about y 1300-1920, centred, arms crossed or hands up, reacting in time (not lip-synced at this size).
- Stacks and phone-style cards: centre, often tilted or pushed up in 6-19 frames.

## Colour and type (recorded, not taken)
Frame luma: the post-card scenes are white (#f0f0f0 to #e0e0e0, sampled from frames 8 s and 56 s); the token and chat scenes are near-black with red and green accent rows (#d01020 red and green rows, sampled at 75 s); the 3D bookshelf and rack scenes are dark (#101010 to #303030). Full record and palette in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Position: top centre, one or two lines, fixed while the stage moves.
- Chunking: about 2 to 6 words per chunk; the chunk changes at the clause end.
- Build: words appear with the voice; said words stay full colour; the current word is inside a blue selection box with corner handles (C3 in captions-and-covers.md).
- Highlight: one key word per chunk ("…", "…", "…", "…", "…", "…", "…").
- Entrance: box and text together, no slide (by eye on strips-0 and strips-1).

## Host
The same 2D cartoon man as the other speedy_devv reels: bottom third, red shirt, green visor. He points, holds up hands, crosses his arms, rubs his chin and raises a thumb, in time with the caption. He is never the subject of a move. "…" would be wrong; he is present in almost every scene but small.

## Beat map
| Time (s) | Job | On screen (from review_notes.json; by eye) |
|---|---|---|
| 0-6 | hook: one person, every launch | a dark starburst motif, then "…" |
| 6-17 | who | white post cards: an account profile and a timeline from May 2024 to Sep 2026 |
| 17-30 | the launch-day posts | three launch-day posts with dates ("…", "…", "…") and a "…" card |
| 30-42 | why it matters | a hidden-instructions text triangle; a dark card with "…" and "…" bounty; "…" |
| 42-55 | what a model does | chat window with a refusal; "…" on phone AI icons; "…" token and next-token table |
| 55-76 | tokens and probabilities | tokenizer panels: "…" split into tokens with ids; next-token probability bars; "…" |
| 76-95 | the trick | tokenizer "…" (4 tokens) against leetspeak (12 tokens); "…"; "…"; out-of-distribution label |
| 95-110 | hidden in plain sight | a normal post with hidden characters; the "…" card; "…" text card |
| 110-124 | the three reasons | probability never zero (paper card); long prompts and "…" bar on a GPT model; red team split across 100 chats |
| 124-137 | so what | a bookshelf backdrop; "…" quote card; "…" |
| 137-149 | the rule and the CTA | an agent permission card "…", "…", then a follow card |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Starburst motif bloom | 0-6 | a radial burst of thin marks that rotates and dims (by eye) | starburst (components.md, drawn object) |
| Post-card rise | 6-17 | cards rise into place (push -87 px, 9 frames at 4.4 s, peak 97%) | vertical push |
| Launch-day stack | 17-30 | posts pile up one by one; zoom 0.96 at 6.7 s, zoom 0.92 at 15.4 s (10 frames, peak 70%) | zoom punch; stack |
| Tokenizer rows highlight | 55-95 | token chips light up on the word; next-token bars fill (by eye on frames) | tokenizer panel (new piece) |
| Probability bar race | 60-95 | 5-7 bars change length; no measure of frames (by eye) | bar list (new piece) |
| Slide to a new panel | 53.7 | +234 px, zoom 1.15, 15 frames (vertical move) | vertical push |
| Slide with a hold | 56.2, 62.5 | -183 px (14 frames), -226 px (11 frames) | vertical push |
| Bookshelf drift | 124-137 | a slow 3D library backdrop, big change 58 frames at 99.8 s (peak 63%) | 3D backdrop (new, not built) |
| Whip | 129.6 | horizontal -33 px, 24 frames | whip slide |
| Permission card | 137-149 | a fixed card, a pulse on "…"; peak 85% change at 134.6 (10 frames) | confirm card (new) |

## Transitions
- Colour swaps: white and dark stage flips at about 3-8 s, 25-30 s and 93-103 s (by eye on strips; measured big changes 97-99% at 4.4 s and 29.0 s).

- Pushes: 9 vertical moves of 6-19 frames between 53 and 146 s, with up to -226 px.
- One hard cut (17.27 s, 1 frame, 52% change). Zoom punches at 6.7, 15.4, 28.1, 78.5, 110.1 s (0.85 to 0.96).
- No glitch, wipe, shatter or morph seen (by eye).

## Pacing
- Picture events per 10 s (real-sfx): 4.43. Median gap 0.25 s. Longest gap 1.8 s. Mean loudness -17.2 dB.

## Sound
- Voice: one TTS voice, active 93%, -16.5 dB active. Pace about 215 words a minute (words.json timing, measured).
- Effect hits: 24 kept (9.7 a minute, measured): pop 12, hit 11, tick 1. 20 of 24 land on a word with no measured change; 4 on an entrance or small change. None on a big change (0 of 19 big changes have a hit within 0.25 s).
- Machine labels (earshot, hits-described.json, top label per hit): "…" 10, "…" 5, "…" 2, "…" 2, "…" 2, "…" 1, "…" 1, "…" 1. Machine tags only; not confirmed by ear.
- Voice silences of 0.3 s or more (sound_map.md, measured): one, at 57.8-58.1 s, after "…". Nothing fills it.
- Music bed: none in practice. Stem active 2%. rea-video's tempo ([label], strength 28) and earshot's ([label]) disagree; no steady beat grid claimed.
- Loudness -[label], true peak -0.3 dBTP (earshot, measured).

## Sound map (one row per effect hit; from measure/sound-map.md, not confirmed by ear; first 10 rows shown, full list in measure/sound-map.md)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 13.47 | 404 | pop | 36.6 | day | small entrance (card) | no |
| 14.36 | 431 | hit | 42.3 | 5 | word only | no |
| 14.82 | 445 | pop | 25.1 | .5 | word only | no |
| 45.82 | 1375 | hit | 49.6 | extra | word only | no |
| 47.25 | 1418 | hit | 48.1 | requests | word only | no |
| 67.63 | 2029 | pop | 32.1 | anything | word only | no |
| 67.95 | 2038 | pop | 22.5 | like | word only | no |
| 68.23 | 2047 | pop | 38.4 | it. | word only | no |
| 68.62 | 2059 | pop | 21.7 | I | word only | no |
| 68.77 | 2063 | hit | 43.1 | can't | word only | no |
Remaining 14 hits: see measure/sound-map.md. Music drops: none. Music swells: none of 6 dB or more.
Placement rules this reel follows (measured, counts as stated): (1) effects follow words, not cuts: 20 of 24 hits sit on a word with no picture change; (2) no hit on a big change (0 of 19); (3) one 0.3 s voice pause in 149 s (after "…"), so the reel is close to continuous voice. Any rule beyond these needs an ear check.

## Heard by earshot (machine listening, not by ear)
- Integrated -[label], true peak -0.3 dBTP; voice-led mix.
- The machine labels in the hits table above are the palette: air whooshes and swishes on words, plus a few soft pops; no music.
- Tempo estimate [label], not a bed.

## Signature moments
1. The launch-day stack of post cards on "…" (17-30 s).
2. The tokenizer "…" split, 4 tokens against 12 (76-95 s).
3. The permission card "…" as a closing rule for tools you build (137-149 s).

## What to copy (mechanics only)
- Word-synced caption with the selection box on the key word.
- Effects on words, not on cuts: one soft whoosh or pop per word the viewer needs to hear.
- A stacked reveal of proof cards (post cards with dates) before the claim.
- A token-level panel that splits one short sentence into chips and changes the odds bars as words are added.
- A closing permission card as a closing rule for tools you build, then a follow CTA.

## What not to copy
- The named person, his posts, his avatar and his hidden-instructions text (his content).
- The cartoon host, his clothes and his face (his character).
- The bounty numbers and the research paper card (their claims; any number we use must be ours and sourced).
- The white and dark flip palette and the blue selection box colour (his colours).

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, first frame, pattern interrupt) | captured: a starburst motif, then a question caption; no pattern interrupt beyond the question |
| Camera (push, pull, pan, whip, shake, ramps, freeze, stutter, reverse, zoom-through) | captured: pushes, zoom punches (0.85-1.15), one whip at 129.6 s; no shake or reverse seen |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured: colour flips, pushes, one 1-frame cut; no glitch seen |
| Layout (zones, split, PiP, grids, depth, 3D, safe areas) | captured: caption top, stage middle, host bottom third; 3D backdrops |
| Type (kinetic type, label pops, tickers, progress bars, highlights, stickers) | captured: selection-box highlight, label pops on card titles, probability bars |
| Look (grade, glow, grain, vignette, texture, outline) | captured: flat, a glow on the starburst; no grain |
| Elements (recurring components, characters, mascots, props, icons) | captured: post cards, tokenizer panel, chat window, permission card; the host |
| Rhythm (new thing every N s, cuts on beats or words, breathing room, silences) | captured: a burst every 2.22 s; 20 of 24 effects on words |
| Sound (music, effects, voice pace and energy) | captured: no bed, 24 machine-labelled effects, voice 93% |
| Story (script shape, CTA, loop, branding, description, numbers) | captured: named person, the launch-day record, why it works, the trick, three reasons, the rule, follow CTA; description read in source.md |

## Seen on the slow pass
The 1 fps sheet and both strips were read; the 2 fps sheet (measure/sheet-2fps.jpg) was not separately read for this entry.

## Not captured / uncertain
- Likes 39,570 and comments 173 from yt-dlp. Views 1.1M from the grid read 2026-12-10, not measured.
- Effect kinds are estimates (rule of thumb and machine labels); nobody listened to the hits.
- The rows in the sound map above were not checked by ear; the word column is from the sound map, not a listen.
- The rea-video verdict (code/template 62%, [label]%, AI video 1%) was merged after review; the 3D look was read by eye and is not confirmed beyond that.
