# Style entry: speedy_devv, reel DeSTTeiJCTb
Same creator as the other speedy_devv entries (see `speedy_devv-DeyusrQMOmi`, `speedy_devv-DeRhrhdMuTh`, `speedy_devv-DfzVd7dMpGl` for the same host and caption system); this entry records what this reel adds.

## In one line
[label] s explainer that opens on a rights claim, then walks through how a console emulator works with word-synced captions and a cartoon host, and ends on a keyword comment CTA ("…").

## Numbers (measured)
- Length 107.87 s, 3236 frames, 1080x1920, 30 fps.
- Motion above 6 levels (check.py): 3.3%. Above 20: 1.9%. Above 40: 1.2%.
- Bursts 38 (one every 2.84 s). Big changes 6 (median 6 frames). Quiet frames 72% (check.py) / 72.5% (measure.md).
- Hard cuts (1-frame changes): 2 small ones at 6.37 s and 7.03 s (8% change each, look-based). No hard cut above 20% change.
- Colour flips (dark to white stage and back) at 13.1 s (6 frames, 99%), 27.2 s (5 frames, 81%), 41.9 s (6 frames, 32%).
- Voice: active 91% of the reel, active level -16.5 dB (mean -16.9 dB). Whisper word timing: 404 timed words in the voice track, about 225 a minute (words.json; the machine transcript has 395 words).
- Music stem: active 3% of the reel, active level -24.2 dB, mean -39.4 dB. No bed in practice.
- Effect hits kept by sfx_profile: 1 (a soft pop at 95.64 s, 48.6 dB under the voice). Nothing else survives the bleed filter (104 quieter-than-30-dB onsets dropped).
- Mix: integrated -[label], true peak +0.1 dBTP, mean -16.9 dB, peak -0.7 dB.
- Base reference (second line of check.txt, the reference passed to the scaffold): bursts 29 every 3.11 s, big changes 9 (median 1 frame), quiet 83%, motion above 6 at 2.7%, above 20 at 1.2%.

## Layout zones (1080x1920, estimated from sheet.jpg and frames)
- Caption band: top centre, about y 200-320, one to two lines, the same place for the whole reel (by eye).
- Stage: the full upper and middle of the frame, y about 300-1300, where the diagrams, chips, cards and phone-style UI sit (by eye).
- Host: bottom third, about y 1300-1920, centred, the cartoon host from the reference (by eye). He is in almost every scene, small, and is never the subject of a move.
- No safe-area collision found: the caption sits above the Instagram header zone, the host sits at the bottom edge (by eye).

## Colour and type (recorded, not taken)
Frame luma: dark scenes near #000-#101010 with a faint blue tint (#001020 to #102030, sampled quantised from frame 8 s); white stages for 13 to 41 s and parts of 80 to 105 s. Full record in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Position: top centre, one or two lines, never moves while the stage moves.
- Chunking: about 2 to 6 words per chunk (by eye on the sheet); a chunk is replaced at the clause end.
- Build: words appear as the voice says them, the said words stay in full colour and the current word sits inside a blue selection box with corner handles (same mechanic as C3 in `captions-and-covers.md`, seen first on `speedy_devv-DeyusrQMOmi`).
- Highlight: one key word per chunk ("…", "…", "…", "…", "…", "…").
- Entrance: the box and the text appear together, no slide (by eye on strips-0).

## Host
[label] cartoon man (red shirt, green visor, bottom third). He points, shrugs, scratches his head, raises a hand, and holds his arms out, in time with the caption. No lip sync is visible at this size (by eye). He does not move the camera and is not a cut point. The character is his; never copy him (see look.md for the record only).

## Beat map
| Time (s) | Job | On screen (from review_notes.json; by eye on the 1 fps sheet) |
|---|---|---|
| 0.0-9.5 | hook: the rights claim | PS5 towers on black, GTA and Spider-Man cards; "…" |
| 9.5-19.5 | the community | towers with a ring of small avatars orbiting; "…"; an emulator card fades in |
| 19.5-29 | what boots | console and PC side by side, GTA, Spider-Man and Silent Hill 2 cards; "…" |
| 29-46 | why it is hard | white stage: [label] and PC CPU, a question mark, code translated; the host scratches his head |
| 46-60 | same processor | PS5 chip and PC chip with an equals sign; Intel or AMD swap; "…" |
| 60-75 | what is missing | dark stage: code snippet, "…", "…", "…", "…", "…" |
| 75-92 | the translator | an emulator card answers each call; shader arrows into a Vulkan badge; "…" |
| 92-103 | the limits | Silent Hill 2 and GTA screenshots as framed cards; "…"; "…"; "…" |
| 103-108 | the second tool and the CTA | a second card (a porting tool); a double-click on a Windows app; "…" |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Word-to-object reveal | every 2-6 s | each object enters on the word that names it (CPU, code, card); by eye on strips | caption-to-object trigger (components.md, if built) |
| word 1 | throughout | blue outline with four corner handles, grows to the word width | C3 caption (captions-and-covers.md) |
| word 2 | 9.5-19.5 | a ring of small round avatars around the towers, drifting (by eye) | particle ring (new piece, not built) |
| word 3 | 13.1, 27.2, 41.9 | 6, 5 and 6 frames (99%, 81%, 32% change) | colour flip (new, not built) |
| word 4 | 19.6 | 7 frames, -62 px (peak 17%) | vertical push |
| word 5 | 78.4 | 10 frames, -54 px, peak 96% (measured) | vertical push |
| word 6 | 83.3, 99.5 | 0.96 and 0.92 zoom over 8-10 frames | zoom punch |
| word 7 | 75.6 | 10 frames, -23 px, zoom 0.85 | slide |
| word 8 | 97.8 | 13 frames, -59 px, zoom 0.96 (peak 96%) | vertical push |
| word 9 | 101.8, 103.8 | 5 frames (-75 px) then 6 frames (-132 px, peak 58%) | vertical push |

## Transitions
- Most scene changes are colour swaps or pushes, not cuts: the stage flips dark to white and back (13.1, 27.2, 41.9 s), or the stack slides up.
- The two 1-frame changes (6.37 s, 7.03 s) are small content swaps, not hard cuts (look-based, 8% change).
- The tool's own transition count for the whole reel: cut 3, wipe 3, blur 1 (rea-video; the eye reads these as colour flips and pushes, so treat its labels as hints).

## Pacing

## Sound
- Voice: one TTS voice, active 91%, -16.5 dB active. About 225 words a minute (words.json).
- Effect hits: 1 kept (95.64 s, soft pop, 48.6 dB under the voice). Real-sfx counts 28.6 sound events per 10 s, 4.7 on picture events, but 23.9 per 10 s are the voice's own onsets. No effect design is present (measured: sfx_profile; machine listening agrees: earshot tags the hits as speech and room).
- Voice silences of 0.3 s or more (sound_map.md, measured): 10.75-11.05 s after "…", 13.1-13.45 s after "…", 41.9-42.2 s after "…", 64.25-64.6 s after "…" Nothing fills them.
- Music bed: none in practice. Stem active 3%. rea-video's tempo estimate ([label], strength 8.4) and earshot's ([label]) disagree; no steady beat grid is claimed. Treat as no bed.
- Loudness -[label], true peak +0.1 dBTP (earshot, measured).

## Sound map (one row per effect hit; from measure/sound-map.md, not confirmed by ear)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 95.64 | 2869 | pop | 48.6 | shows | small entrance (a card) | no, not heard; the only hit kept |
Voice silences of 0.3 s or more: four (see Sound). Music drops: none (no bed). Music swells: none of 6 dB or more.
Placement rules this reel follows (measured, counts as stated): (1) one kept effect hit in 108 s, so the captions and the moves carry the reel; (2) four 0.3-0.35 s voice pauses, each after a word that ends a clause; (3) no effect on any big visual change (0 of 6 big changes have a hit within 0.25 s). Any rule beyond these needs an ear check.

## Heard by earshot (machine listening, not by ear)
- Integrated -[label], true peak +0.1 dBTP; voice-led mix.
- Music tempo estimate [label] (machine), not a confirmed bed.
- The single hit is the only non-voice sound; its label was not reviewed (hits-described.json has one entry).

## Signature moments
1. The opening rights claim over the towers, with avatars orbiting (9.5 s), as a single held shot.
2. The colour flip to a white stage for the "…" comparison (27 s, 6 frames).
3. The stacked push on "…" (97.8 s, 13 frames with a 0.96 zoom, then the CTA card).

## What to copy (mechanics only)
- Word-synced caption with a selection box on the key word (C3); one key word per chunk.
- Objects enter on the word that names them, one at a time; no slide-in.
- A small host in the bottom third who reacts in time with the caption, never the subject of a camera move.
- A stack of two or three short pushes (5-13 frames) to change the scene, not hard cuts.
- A keyword comment CTA as the last line of the caption and the reel (the bank copies the mechanic, not the keyword).

## What not to copy
- The cartoon host, his face, colours and clothes (his character; never ours).
- The orbiting avatar ring, the PS5 and console art and the game screenshots (his footage and art).
- The blue selection box colour and the dark-and-white flip palette (his colours).
- The rights-claim wording and the "…" keyword as text (theirs).

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, first frame, pattern interrupt) | captured: a rights claim over the towers; no pattern interrupt beyond the caption |
| Camera (push, pull, pan, whip, shake, ramps, freeze, stutter, reverse, zoom-through) | captured: pushes and zooms (0.85-0.96); no shake, ramp, freeze or reverse seen |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured: colour flips and pushes; 2 one-frame changes; no glitch or light leak seen |
| Layout (zones, split, PiP, grids, depth, 3D, safe areas) | captured: caption top, stage middle, host bottom third; 3D only as a drawn scene |
| Type (kinetic type, label pops, tickers, progress bars, highlights, stickers) | captured: selection-box highlight; no tickers |
| Look (grade, glow, grain, vignette, texture, outline) | captured: flat, no grain; by eye |
| Elements (recurring components, characters, mascots, props, icons) | captured: a cartoon host, object cards, a ring of avatars |
| Rhythm (new thing every N s, cuts on beats or words, breathing room, silences) | captured: a burst every 2.84 s; four voice pauses |
| Sound (music, effects, voice pace and energy) | captured: no bed, one effect hit, voice 91% |
| Story (script shape, CTA, loop, branding, description, numbers) | captured: rights claim, what it is, how it works, the limits, comment CTA; description read in source.md |

## Seen on the slow pass
The 2 fps sheet (measure/sheet-2fps.jpg) was not separately read for this entry; the 1 fps sheet and strips carry the beats. Not checked: whether the host lip-syncs at full size.

## Not captured / uncertain
- Likes 101,241 and comments 3,351 from yt-dlp (Instagram's API as reported). Views 1.5M from the grid read 2026-12-10, not measured.
- Sound kinds for the one hit are estimates; no ear check of the hit.
- Host lip sync and character detail: by eye only, and not used in the builder.
- The rea-video verdict (code/template 100% after merge) and the strips' colour flips were read by eye; the tool's transition labels are hints.
