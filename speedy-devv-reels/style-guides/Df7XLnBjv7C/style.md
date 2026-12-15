# Style entry: speedy_devv, reel Df7XLnBjv7C
Built 2026-12-11 from the saved reel (146.03 s, 1080x1920, 30 fps, 4381 frames) with rea-video, measure.py, check.py, sfx_profile, sound_map, earshot and real-sfx. Raw capture: source.md. skill-only look: look.md.
Same creator as the other speedy_devv entries. This is a long explainer (146 s), so it is the slowest-cut explainer in this set on picture; it records what this reel adds (see filings.md).

## In one line
[label]-second explainer of one idea (a quantum computer and Grover's search), built as one procedural 3D scene per sentence, with a cartoon presenter beside the scene and word-by-word captions that highlight each key word.

## Numbers (measured)
- Length 146.03 s, 4381 frames at 30 fps, 1080x1920. Words in the transcript: 509, about 209 a minute (words.json).
- Motion above 6 levels (check.py): 16.4%; above 20: 9.2%; above 40: 4.9%. Mean diff top 5.81, bottom 7.12.
- Bursts 34 (one every 8.59 s, check.py). Big changes 29 (median 37 frames). Quiet frames 46% (check.txt).
- Same clip, measure.py: motion above 6 at 20.0%; bursts 30 every 4.87 s; quiet 39.9%. The two tools use different thresholds; the pacing comparison uses check.py only.
- Voice: 84% of the reel active, -16.4 dB active (stem). Music stem: 1% active, about -33 dB active (effectively no bed in the stem; earshot's beat grid is on the whole mix).
- Effect hits kept: 12 (4.9 a minute); first at 53.57 s; gaps median 0.59 s, longest 53.57 s (nothing before the first hit at 53.6 s). Kinds (rule of thumb): hit 6, pop 4, whoosh down 1, whoosh 1. Stem bleed dropped: 102 onsets.
- Mix mean -17.1 dB, peak -0.7 dB; integrated -[label], true peak -0.5 dBTP (earshot).
- Base reference (second line of check.txt): bursts 29 every 3.11 s, big 9, quiet 83%.


## Layout zones (1080x1920, by eye on the sheets)
- Scene: full frame, y 0 to about 1450 (the 3D scene fills the top and middle).
- Host: lower centre, y about 1450 to 1920 (a waist-up cartoon, about 400 px wide).
- Captions: top band, y about 300 to 380 (single line; the key word in a blue box).
- Dial counters and the chip: centred in the scene, y about 700 to 1100 when shown.

## Colour and type (recorded, not taken)
Background, palette and type: see look.md. Record only: the scene is dark, the captions are white and sans-serif, the key word has a blue outlined box.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Chunks of 1 to 3 words, rolling word by word; each word appears in a fixed place.
- Key word in a blue outlined box (a bounding box that snaps on at the word and holds for the chunk).
- A held key term: a single word stays on screen for about 1 s on a key idea (e.g. "…", "…"), as in the existing option "…".
- Entrance per chunk: a short fade; chunks change on the word starts.

## Host
A cartoon presenter, waist-up, red shirt, teal visor. Gestures on sentence starts: arms crossed, both hands up, a pointing finger, a shrug. He moves little between gestures (small body sways). The host is the only person in the reel.

## Beat map (review_notes.json, from the 1 fps sheet; times +/- 1 s)
| Time (s) | Job | On screen |
|---|---|---|
| 0-10 | hook | gold capacitor rings over a pink chip core; the claim in captions; host arms crossed |
| 10-25 | random guess | dial counters roll ("…", "…"); a red X over a grid; "…" captions |
| 25-55 | the suitcase lock | a suitcase with three dials 000 to 999; host pointing; "…", "…" |
| 55-70 | qubit | a switch with 0 or 1 and a pink-lit qubit on a chip; "…", "…" |
| 70-90 | the wave | grid floor, rising wave; "…", "…", "…" |
| 90-115 | the trick | circuit panels, the right code flipped, the mirror over the average; host hands up |
| 115-135 | the fridge and the catch | gold rows, the chip; "…", "…" captions |
| 135-146 | close | host with both hands out; the grid floor |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Vertical push between scenes | 3.13 s | move 373 px over 31 frames (about 1 s); peak change 51% | Scene in/out (§6) |
| Vertical move | 12.03 s | 96 px over 15 frames; peak change 82% | Scene in/out (§6) |
| Whip slide with zoom | 13.53 s | 30 px horizontal over 11 frames with zoom 1.08 | Camera travel (§6) |
| Dial counter roll | 10-55 s | digits roll 000 to 999 digit by digit (a split-flap look) | Split-flap counter (§6) |
| Key-word box | throughout | blue box snaps on at the word; holds for the chunk | captions §4 |
| Zoom punch on a word | 70.45 s | zoom 0.92 on the word "…" (a pop) | Zoom punch on sounds (§6) |
| Held key term | e.g. 55-70 s | a one-word chunk held about 1 s | captions §4 (held key term) |
| Host gesture | sentence starts | arm and hand moves, a pointing finger, both hands | host (§5) |

## Transitions
- Mostly hard cuts or short vertical pushes between sentence scenes (the 29 big changes; 3 at the 1-frame cut scale).
- A few 1-frame cuts inside one scene.
- No flash, wipe or shatter found.

## Pacing
New thing on screen every 8.59 s (34 bursts, check.py); quiet 46% of frames. Long scenes (the 37-frame median big change) are where the motion sits.

## Sound
- Voice: 84% active, -16.4 dB, 509 words, about 209 a minute (fast delivery).
- Music: no bed in the stem (1% active at about -33 dB). Earshot reads a beat grid at [label] on the mix, not a bed.
- Effects: 12 hits kept, 4.9 a minute, none before 53.6 s; a cluster of seven between 53.6 and 55.4 s around the words "…", "…", "…", "…", "…", "…".
- Silences of 0.3 s or more: five (5.2, 7.15, 11.6, 26.8, 34.75 s), none with effects inside (sound_map.md).

## Sound map (one row per effect hit; measured, kinds are estimates)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 53.57 | 1607 | hit | 23.3 | why | word only (no measured change) | no |
| 54.01 | 1620 | hit | 31.9 | every | word only | no |
| 54.31 | 1629 | pop | 35.4 | answer | big change, content change | no |
| 54.43 | 1633 | hit | 42.3 | answer | big change, content change | no |
| 54.83 | 1645 | hit | 46.9 | once | word only | no |
| 55.14 | 1654 | hit | 41.0 | on | word only | no |
| 55.40 | 1662 | hit | 47.7 | own | word only | no |
| 58.62 | 1759 | whoosh down | 47.2 | right | word only | no |
| 68.34 | 2050 | whoosh | 44.2 | It | word only | no |
| 70.45 | 2114 | pop | 22.6 | that | big change; zoom 0.92 | no |
| 71.04 | 2131 | pop | 26.2 | check | word only | no |
| 109.23 | 3277 | pop | 33.2 | about | word only | no |

Placement rules this reel follows (counts from the table; not checked by ear):
1. Nothing before 53.6 s: the first 37 percent of the reel has no effects, so the picture carries it.
2. Seven of the twelve hits fall in one 2 s window (53.6 to 55.4 s), on the words of one sentence.
3. Three of the twelve hits land on a big visual change (54.31, 54.43, 70.45); nine land on a word only.

## Signature moments
1. The dial counters rolling 000 to 999 on the suitcase (the metaphor made visible).
2. The wave on the grid floor rising over the scene as the sentence runs.
3. The mirror step: the right code flipped and the average line mirrored (the "…" scene).

## What to copy (mechanics only) / What not to copy
Copy: one 3D scene per sentence with a single metaphor object (the dial, the chip, the wave); the blue key-word box; a held key term; long pushes between scenes; the host's gesture on each sentence start.
Do not copy: the cartoon presenter, the 3D art, the chip and dial designs, the grid floor, the colours and the type (see look.md).

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, pattern interrupt) | captured: a claim over gold rings and a chip core; no interrupt found |
| Camera (push, pull, pan, whip, shake, ramps, freeze, reverse, zoom-through) | captured: vertical pushes (31 and 15 frames), a whip with zoom 1.08, one zoom punch; no shake or freeze found |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, blur) | captured: hard cuts and pushes; no flash, wipe, shatter found |
| Layout (zones, split, PiP, grids, depth, 3D, safe areas) | captured: scene top, host bottom centre, captions top band |
| Type (kinetic type, labels, tickers, highlights, stickers) | captured: word chunks, blue key-word box, dial tickers, held key term |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only |
| Elements (recurring components, characters, props, icons) | captured: the presenter, dial counters, chip, grid floor |
| Rhythm (new thing every N s, cuts on words, breathing room, silences) | captured: one new thing every 8.59 s; five silences; word-start cuts on 3 of 12 hits |
| Sound (music, effect kinds, voice pace) | captured (machine): no bed; 12 hits; voice 209 words a minute |
| Story (script shape, CTA, ending, branding, description, numbers) | captured: claim, mechanism, catch, close; no CTA keyword; description in source.md |

## Seen on the slow pass
The 2 fps sheet was not read for this reel (not checked; the 1 fps sheet and both strips were read). Beats come from the 1 fps read; the held key terms in the strips were confirmed.

## Not captured / uncertain
- Effect kinds are rule-of-thumb guesses; nobody listened to sfx-hits.mp3.
- Earshot's beat grid ([label]) is on the mix and not a bed; no music tempo claimed.
- Motion numbers differ between check.py (16.4%) and measure.md (20.0%); both are stated.
- The 2 fps sheet was not read (see above).
- Views (888K) are from the grid read, not from the API.
