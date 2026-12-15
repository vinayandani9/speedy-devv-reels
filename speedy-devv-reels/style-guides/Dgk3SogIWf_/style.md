# Style entry: speedy_devv, reel Dgk3SogIWf_
Built 2026-12-11 from the saved reel (68.9 s, 1080x1920, 60 fps source) with rea-video, measure.py, check.py, sound_map.py, sfx_profile.py, earshot and real-sfx. Raw capture: source.md. Same creator and house style as the other speedy_devv entries; this entry records only what this reel adds. Look and type for this skill are in `look.md` (not for the builder).

**Label warning:** rea-video's review labels all five shots "…" (after the by-eye merge). That is not the whole story: the opening and most of the parts section are real footage of a PC build on a wooden desk, with a few rendered close-ups. The real/render split is not settled (see Not captured).

## In one line
A build-order explainer that mixes real footage of parts on a wooden desk and some rendered close-ups, with labels that point at each part as the voice names it, word-by-word captions in the top band, a cartoon presenter in the lower frame, and no effects on the voice pauses (there are none): the rhythm comes from the camera moves on each part.

## Numbers (measured)
| | this reel | base: sudoengineer.ai DgnUHH_siVq (check.py) |
|---|---|---|
| Length | 68.9 s | 90.2 s |
| Motion >6 levels (check.py) | **13.5%** | 2.7% |
| Motion >20 / >40 (check.py) | 5.4% / 2.5% | 1.2% / 0.7% |
| Bursts (check.py) | 21, every 6.56 s | 29, every 3.11 s |
| Big changes (check.py) | 7, median 35 frames | 9, median 1 frame |
| Quiet frames (check.py) | **43%** | 83% |
| measure.py (for the record) | motion 19.4%, 20 bursts every 3.45 s, 11 big, quiet 26.9% | |
| Picture events per 10 s (learn_style) | 3.05; median gap 0.28 s; longest 2.2 s | - |
| Effect hits | 4 kept (3.5 a minute), first at 1.83 s; 50 dropped as bleed (sfx.md) | |
| Voice | mean -17.4 dB, active 90% of the reel, active level -16.9 dB; no pauses of 0.3 s or more | |
| Music stem | mean -43.7 dB; active 4% of the reel at -30.3 dB; about 13 dB under the voice when active | |
| Mix | mean -17.3 dB, peak -4.4 dB, integrated -[label] (earshot) | |

Measure.py and check.py disagree a lot on motion here (19.4% against 13.5%) and on bursts. The reference comparison above uses check.py only, as the builder does.

## Layout zones (1080x1920, from measure.py's 16 bands and frames)
| Zone | y | What |
|---|---|---|
| Caption | about 300-420 | one line, top centre, with a thin box on the key word (a number or a part name) |
| Stage | about 450-1400 | the real or rendered object: the case, the board, the socket, the cooler; the busiest bands (9-13) |
| Labels | on the stage | small white pills with a thin leader line, placed on parts ("…", "…", "…", "…", "…") |
| Presenter | about 1400-1920 | the cartoon host, centred, lower third, cut at the waist |
| Bottom caption (some shots) | about 1700 | a second caption line ("…", "…") |
Activity per 120 px band (measure.py): 1.25 1.64 2.68 4.26 5.49 7.56 8.72 9.07 9.1 9.15 8.78 8.21 8.56 8.89 7.53 7.04 (top to bottom).

## Colour and type (recorded, not taken)
Real footage is warm and mid-grey (wood desk, grey and white cases); the renders are near-black (#0c0c0c, 22% of sampled pixels), with a grey ramp (#242424 18%, #545454 5%, #9c9c9c 2%). Accents: a white caption, a red X and a green check on the "…" shot, a red leader line. Full palette and type are in `look.md`.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Top centre, one line, 2-4 words per chunk; the chunk is on screen from its first word (build-ahead: unspoken words grey, the spoken word white), replaced in one or two frames.
- Key word: thin outlined box for the number or the part name ("…", "…", "…", "…", "…", "…").
- A second caption band at the bottom for the BIOS shots (about y 1700).

## Host
[label] cartoon presenter (brown hair, green visor glasses, red tee), static in the lower third, about 6 holds: arms crossed, hand up at the chin, a finger pointing at the stage, both hands open, a thumbs-up-style hold. Mouth flaps; no walk.

## Beat map (from the 1 fps sheet, ±1 s; rea-video shot labels merged)
| Time (s) | Job | On screen |
|---|---|---|
| 0-2 | hook | a finished white case on a wooden desk; "…" |
| 2-8 | the parts | the parts laid out in a grid with labels ([label], Case, Cooler, Power supply, [label], Graphics card, Motherboard); "…" |
| 8-14 | the board | the motherboard on its box; the socket in the case; "…" |
| 14-22 | the CPU | a CPU drops onto the socket; the gold triangle; "…", "…" |
| 22-30 | the paste and cooler | the thermal-paste dot; the spread; the cooler's pressure on the socket |
| 30-40 | RAM and M.2 | RAM slots 2 and 4 with a "…" label; the [label] slides in at an angle; one screw |
| 40-48 | the case | board into the case, PSU below |
| 48-55 | the cables and the GPU | power cables to the board and CPU; the GPU goes in |
| 55-60 | the classic mistake | a monitor plugged into the motherboard with a red X; the cable to the GPU with a green check |
| 60-66 | airflow | "…", "…": airflow on the case |
| 66-69 | BIOS and the close | the BIOS screen with XMP / EXPO; RAM at 3500 vs 4800 "…"; "…", "…" card |

## Kinetic moves (frame counts from measure.py and the strips at 30 fps; estimated eases)
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Camera push on the board | 4.9 | a 72-frame move (65 px vertical, 76% peak change) | camera push (measure hint: vertical push) |
| Zoom punch | 7.9 (x1.08), 14.4 (x1.04), 59.6 (x0.85) | short push-in or push-out over 8-22 frames | camera |
| Whip | 10.3 | a 22-frame horizontal move (34 px) | whip (`ui-explainer-keycap.md` §7) |
| Part swap | 17.8, 26.0, 30.4, 35.0, 37.8, 41.1 | each swap changes the object in 12-70 frames (estimated) | cross-cut on the part |
| Hard cut | 34.8 | a single-frame cut between two cameras | hard cut |
| Label pop | on each part's word | a label pill pops in over 3-6 frames with a leader line | label (components) |
| Bottom caption swap | about 65-68 | the BIOS text band replaces the top caption | caption band |

## Transitions
Mostly camera moves and object swaps. Big changes (check.py): 7, median 35 frames. One single-frame hard cut at 34.8 s; the rest are 12-70 frame changes (estimated, by eye). The longest camera move is the 72-frame push at 4.9 s. No flash, glitch or wipe.

## Pacing
- A new thing on screen every 6.6 s by check.py (21 bursts), 3.45 s by measure.py (20 bursts); quiet 43%.
- Longest still gap 2.2 s (learn_style), the longest of the three reels.

## Sound
- Voice: one narrator, 90% of the reel, mean -17.4 dB, no pauses of 0.3 s or more (the voice runs without a breath gap).
- Effects: 4 kept hits (3.5 a minute), first at 1.83 s on "…": a hit, a whoosh on "…" at 22.68 s, a hit on "…" at 31.06 s, a hit on "…" at 46.8 s. 50 hits dropped as bleed (under the voice by more than 30 dB). Nothing else.
- Music: a bed at about -30 dB when active, 4% of the reel (stem); about 13 dB under the voice when present. Tempo estimates disagree: [label] (measure.py, strength 12.7), [label] (rea-video, "…", leaning stock music), [label] (earshot). Earshot tags future bass or rock on 0-4.7 s (weak, machine). Treat it as a quiet bed that is mostly absent.
- Loudness -[label] (earshot); peak -4.4 dB.

## Sound map (from measure/sound-map.md; kinds are rule-of-thumb, not listened)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 1.83 | 55 | hit | 48.2 | but | on the word only | machine only |
| 22.68 | 680 | whoosh | 48.7 | and | on the word only | machine only |
| 31.06 | 932 | hit | 47.0 | and | on the word only | machine only |
| 46.8 | 1404 | hit | 48.1 | closest | on the word only | machine only |

Voice silences of 0.3 s or more: none.
Music drops and swells: none the measure can count (the bed is 4% active).
Placement rules this reel follows (counts from the sound map):
1. Effects sit on words, not on the camera moves: 4 of 4 hits are on a word with no measured change, and none on the 12 big visual changes (0 of 12 with a hit within 0.25 s).
2. Effects are rare (3.5 a minute): the spoken steps carry the reel, not the sound.
3. No effect in any voice pause (there are none).

## Heard by earshot
Machine listening (earshot, 2026-12-11; not by ear).
- Palette in plain words: the four hits are busy transients (a short swish, a soft whoosh, a low rumble, an error buzz as the strongest tag at 46.8 s, weak).
- Music: future bass or rock tags on 0-4.7 s (weak); no steady beat grid.
- Sync to cuts (earshot): 10 cuts; the first three in its sync list (5.0, 29.7, 30.5 s) sit within 90 ms of an onset. The rest were not counted.

## Signature moments
1. The parts laid out and labelled as the voice counts them ("…").
2. The paste dot spreading under the cooler and the dual-channel RAM label.
3. The classic mistake: a monitor cable on the board with a red X, then the GPU with a green check.

## What to copy (mechanics only) / What not to copy
- Copy: a numbered build told as a set of labelled parts; a label pill with a leader line on each part as it is named; a camera push on each stage; a hard cut for the stage change; a caption band for the BIOS screen; effects only on a few words.
- Don't copy: their presenter, their footage, their wording, their parts, the brand names on the boxes, their colours, their CTA line ("…").

## Dimension check
| Dimension | Status |
|---|---|
| Hook | captured: a finished case on a desk and the claim ("…") over it (cover: frame 0, the case) |
| Camera | captured: a 72-frame push at 4.9 s, zoom punches at 7.9, 14.4 and 59.6 s, a whip at 10.3 s, a single-frame hard cut at 34.8 s |
| Transitions | captured: camera moves, part swaps, one hard cut; no flash, glitch or wipe |
| Layout | captured: top caption, stage, labels on parts, presenter lower third, a bottom caption band for BIOS |
| Type | captured: top caption with a key-word box, part labels with leaders, bottom caption band |
| Look | captured by eye: real footage with warm wood and reflections, rendered close-ups; no grade or glow |
| Elements | captured: parts, case, board, socket, cooler, [label], monitor, BIOS screen, airflow arrows, red X and green check |
| Rhythm | captured (measured, two detectors) |
| Sound | captured by numbers; kinds machine-guessed; nobody listened |
| Story | captured: hook, parts count, build order (board, CPU, paste, cooler, [label], case, [label]), the classic mistake, airflow, BIOS, install card, follow card |

## Seen on the slow pass
The 2 fps sheet was not read frame by frame for this reel (only the 1 fps sheet and strips-0). The 1 fps sheet shows the presenter's pose change on most sentence starts and a second caption band at the bottom for the last 15 s.

## Not captured / uncertain
- Views 1.5M, likes 57,934 (yt-dlp; not read off the page), comments 276. Views are from the public grid on 2026-12-10.
- Hashtags: none (see source.md).
- rea-video's label (code_render for all five shots) is contested: the opening, the parts and the case shots look like real footage; some close-ups (the cooler, the motherboard at 25-35 s) look rendered. The label was not used for the look.
- The tempo disagrees across three tools (78, 99 and [label]); the bed is quiet and mostly absent either way.
- Sound kinds are machine guesses; nobody listened to the four hits.
- The strips-1 set was not read frame by frame.
