# Style entry: speedy_devv, reel DfKFymuMwXM
Built 2026-12-11 from the saved reel (17.07 s, 1080x1920, 30 fps, 512 frames) with rea-video, measure.py, sfx_profile, sound_map, earshot and real-sfx. Raw capture: source.md. skill-only look (background, type, palette, character): look.md.
Same creator as the other speedy_devv entries; this is a 17 s sales promo, not an explainer. It records what this reel adds (see filings.md).

## In one line
[label]-second showreel that sells one product by demonstration: a phone-style chat screen types a command, three short full-screen clips made from that command each carry their own view counter, and an orange keyword card at the end asks viewers to comment the keyword for the link.

## Numbers (measured)
- Length 17.07 s, 512 frames at 30 fps, 1080x1920.
- Motion above 6 levels (check.py): 5.8% of frames; above 20: 3.0%; above 40: 1.5%. Mean diff top 1.67, bottom 2.81.
- Bursts 13 (one every 1.31 s). Big changes 3 (median 1 frame). Quiet frames 69% (check.txt) or 69.1% (measure.md).
- Hard cuts: 1 (9.07 s, peak change 53%). Big fades 2 (2.2 s, 18 frames, peak 32%; 4.67 s, 2 frames, peak 49%).
- Voice: 91% of the reel active, active level -23.8 dB (stem). Music bed: 95% active, -13.0 dB active, -10.8 dB under the voice.
- Effect hits kept: 5 (17.6 a minute). Ding 1, hit 3, whoosh down 1 (sfx_profile). Stem bleed dropped: none.
- Mix mean -12.8 dB, peak -2.5 dB; integrated -[label], true peak -1.4 dBTP (earshot).
- Base reference (second line of check.txt, passed to the scaffold): bursts 29 every 3.11 s, big 9, quiet 83%.


## Layout zones (1080x1920, by eye on one frame, measured against the stage)
- Status bar and app header: y 0 to 250, dark chat screen (no clip).
- Clip stage: y 255 to about 1700, full width inside a rounded frame; captions inside it at y about 500 to 560, two or three words per chunk.
- Pill under the clip: y about 1550 to 1660, with the clip title (bold sans, line 1; italic serif, line 2) and a view counter.
- Input bar: y about 1750 to 1870 (the app's composer, with the typed command).
- Phone keyboard: y about 1000 to 1500 during typing shots (it covers the stage while the command is typed).

## Colour and type (recorded, not taken)
Background, palette and type: see look.md. One record only: the captions are white sans, with earlier words dimmed; the view pill is a dark translucent capsule.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Chunks of 2 to 3 words, set in the lower part of the stage at y about 500 to 560.
- Words build one at a time: the current word is bold, words already said stay at normal weight, the next word is faded (the 2-4 frame "…" step).
- Entrance: the chunk fades in on its first word; chunks change on sentence breaks.
- No orange highlight box on the spoken word in this reel (the blue-box treatment is used in reels 2 to 4; this one does not use it).
- The captions are on-screen text for each clip's narration. The Whisper transcript of the reel's audio is a different monologue, so the captions are not word-timed to the audio (see Not captured).

## Host
None. The app screen is the presenter: a typed command, then a status line "…" the command, then the clip. "…" is an answer.

## Beat map (1 fps sheet, +/- 0.5 s; strips for the big changes)
| Time (s) | Job | On screen |
|---|---|---|
| 0.0-2.3 | prompt A | dark chat screen; a command typed letter by letter on a phone keyboard, autocomplete popup at the end |
| 2.3-5.7 | clip A | full-screen 3D clip: a laptop on a charger, then cracked into shards with an orange glow; kinetic caption chunks; view pill counting up to 1,478,148 |
| 5.7-6.6 | prompt B | chat screen, a second command typed |
| 6.6-9.0 | clip B | full-screen clip: a ring of parts that builds into a console shape; captions; pill with a view count near 1.35M |
| 9.0-10.0 | prompt C | chat screen, a third command typed; hard cut at 9.07 s |
| 10.0-13.9 | clip C | full-screen clip: a stylus and a finger over a glass grid; captions with a highlight; pill counting up to 13,365,819; whip slide at 13.47 s |
| 13.9-17.1 | end card | orange keyword card (curly-quoted word in heavy sans, orange), a row of earlier reel thumbnails with view badges sliding across; last frame shows a typed command starting again |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Typed command on a phone keyboard | 0.0-2.2, 5.7-6.6, 9.0-10.0 | letters appear one at a time, autocomplete chip shows the next word; about 30 characters a second | `Typed text` (styles/ui-explainer-keycap.md §6) |
| Status line | after each send | a one-line "…" under the sent message while the clip starts | none: a new component (components.md, see filings) |
| Clip fade in | 2.2 s | a big change over 18 frames (about 0.6 s), peak 32% | Scene in (§6) |
| Word-by-word caption | throughout | words appear one at a time; current word bold, spoken words normal, next faded | captions §4 |
| word 1 | 2.3-6.5 s | the number climbs in steps from about 1,47x,xxx to 1,478,148 in 3 to 4 s, then holds | `Counters` (§6), ticking in a pill |
| word 2 | 9.07 s | one frame, peak change 53%, from clip B to the next typed command | Hard cut (§7) |
| word 3 | 13.47 s | horizontal move 75 px over one frame with zoom 0.85 (measure.md hint) | Scene out / in (§6) |
| word 4 | 13.9-17.1 s | older reel frames slide sideways with view badges; rays on the badge | `Thumbnail rays` (§6) |

## Transitions
- Typed command to clip: the first clip frame arrives after a fade (2.2 s, 18 frames, measured); the exact frame count of other entrances was not counted.
- Clip to next command: a hard cut (9.07 s, 1 frame).
- Inside clip C: one whip slide (13.47 s, 1 frame) between the two shots.
- Card entrance: a slide, no fade (end card).

## Pacing
New thing on screen every 1.31 s (measured). Longest calm: not measured as a count (the 17 s reel has no long hold longer than about 1.5 s).

## Sound
- Voice: a monologue, active 91% of the reel, -23.8 dB active on the stem. Machine transcript is in source.md.
- Music bed: present, active 95% of the reel, -13.0 dB, -10.8 dB under the voice. Tempo not settled: rea-video measures [label] (strength 5.2, weak); earshot's beat grid says about [label] and labels the bed a trap beat with a vocal chop (both machine estimates).
- Effect hits: 5 in 17.1 s (17.6 a minute), all kept; kinds by rule of thumb (sfx.md): ding, hit x3, whoosh down. Confirmed by ear: no.

## Sound map (one row per effect hit; measured, kinds are estimates)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 0.16 | 5 | ding | 23.1 | (first word) | start of the typed command | no (machine) |
| 5.88 | 176 | whoosh down | 45.9 | (monologue) | typed command to clip change, the last letters | no |
| 6.00 | 180 | hit | 47.0 | (monologue) | clip B begins | no |
| 10.75 | 322 | hit | 42.6 | (monologue) | content change inside clip C (small entrance) | no |
| 12.64 | 379 | hit | 24.4 | (monologue) | whip slide area of clip C | no |

Voice silences of 0.3 s or more: one, 0.20 to 0.55 s (0.35 s long), at the start, with 0.16 s of effect inside; music under the voice then 13.6 dB. Music drops: none (no drop of 12 dB or more). Swells: none of 6 dB or more.

Placement rules this reel follows (counts from the table above, not checked by ear):
1. Two of the five hits fall while a command is typed or sent (0.16 s and 5.88 s); the other three fall in the clips (6.0, 10.75, 12.64 s).
2. Big visual changes with a hit within 0.25 s: 0 of 3 (sound_map.md). Hits land on words or small entrances, not on the big cuts.
3. Five hits in 17 s and a music bed that never drops: the bed is the sound, the effects are sparse.

## Signature moments
1. The typed command with the autocomplete chip, then the clip starts with "…" under it.
[label] view counter inside the clip pill that climbs while the clip plays.
3. The end card: a keyword in heavy orange quotes with a row of older clips showing their view badges.

## What to copy (mechanics only) / What not to copy
Copy: a demo that starts with the tool's own input (a typed command in its UI); a proof number inside the demo itself (a counter on each clip); a keyword CTA card that shows earlier results as thumbnails with view badges; a short total length (17 s) with three repeated beats.
Do not copy: the chat app's look, the phone keyboard, the thumbnails and their faces, the orange quote card design and its typography, any clip's art, and the monologue audio.

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, pattern interrupt) | captured: typed command on screen from frame 0 |
| Camera (push, pull, pan, whip, shake, ramps, freeze, reverse, zoom-through) | captured: one whip slide (13.47 s); no push or shake found |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, blur) | captured: hard cuts, one fade-in; the shatter is inside the clip art (not a transition) |
| Layout (zones, split, PiP, grids, depth, [label] safe areas) | captured: chat screen, full-screen clip, pill, end card grid |
| Type (kinetic type, labels, tickers, highlights, stickers) | captured: word captions, counter ticker, pill title; no highlight box |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only |
| Elements (recurring components, characters, props, icons) | captured: chat UI, status line, pill, end card; no character |
| Rhythm (new thing every N s, cuts on words, breathing room, silences) | captured: every 1.31 s; one 0.35 s voice pause |
| Sound (music, effect kinds, voice pace) | captured (machine): bed, five hits; tempo unsettled |
| Story (script shape, CTA, ending, branding, description, numbers) | captured: demo, three proof numbers, keyword CTA; description read in source.md |

## Seen on the slow pass
The 2 fps sheet was read: the clip pills and captions match the 1 fps read; the view counter in clip A moves from about 1.47M to 1.48M before the cut; the end card's last frame starts the command again (a loop). Nothing new beyond the beat map.

## Not captured / uncertain
- Caption timing against the audio: the on-screen captions are not in the Whisper transcript of the audio, so word sync was not checked.
- Music tempo: [label] (rea-video) against [label] (earshot); not resolved.
- Effect kinds are rule-of-thumb guesses; nobody listened to sfx-hits.mp3.
- The 2 fps sheet and the strip frame counts for the typed command were not counted frame by frame.
- Views (905K) are from the grid read, not from the API.
