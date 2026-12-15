# Style entry: speedy_devv, reel DfR1QFwMZhD
Built 2026-12-11 from the saved reel (148.7 s, 1080x1920, 30 fps) with rea-video, measure.py, check.py, sfx_profile, sound_map, earshot and real-sfx. Raw capture: source.md. skill-only look: look.md.
Same creator as the other speedy_devv entries. A long explainer of one company's payment system, built from flat 2D diagram scenes, UI mock-ups and a cartoon presenter; it records what this reel adds (see filings.md).

## In one line
[label]-second explainer of how one payment company keeps card numbers safe and stops double charges, built as a run of short diagram scenes (a globe, a card, a phone checkout, a vault, code panels, a ledger), a cartoon presenter beside each scene, and word-by-word captions with the key word boxed at the top.

## Numbers (measured)
- Length 148.7 s, 1080x1920, 30 fps.
- Motion above 6 levels (check.py): 4.0%; above 20: 2.4%; above 40: 1.5%. Mean diff top 2.08, bottom 1.88.
- Bursts 66 (one every 2.25 s, check.py and measure.md). Big changes 9 (median 6 frames). Quiet frames 69% (check.txt and measure.md 69.2%).
- Voice: 88% active, -16.8 dB active (stem). Music stem: 3% active, -22.3 dB active (no bed in practice).
- Effect hits kept: 6 (2.4 a minute): pop 3, hit 2, click 1 (sfx_profile). Stem bleed dropped: 104 onsets.
- Mix mean -17.3 dB, peak -0.6 dB; integrated -[label], true peak 0.0 dBTP (earshot, on decoded audio). Luma mean 90.4 (the light sections are many).
- Base reference (second line of check.txt): bursts 29 every 3.11 s, big 9, quiet 83%.


## Layout zones (1080x1920, by eye on the sheets)
- Caption line: top band, y about 180 to 280, one or two lines, centred.
- Scene stage: full width, y about 300 to 1450; diagrams sit in the middle.
- Host: lower corner, y about 1450 to 1920 (waist-up, about 380 px wide), beside the scene.
- Code and JSON panels: y about 600 to 1100 when shown.
- Phone mock-up: centred, y about 400 to 1300 when shown.

## Colour and type (recorded, not taken)
Background, palette and type: see look.md. Record only: the background flips between white and near-black by section; captions are dark on white or white on dark; the key word is boxed.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- One or two lines at the top; one to three words per chunk; built word by word.
- Key word in a blue outlined box, snaps on at the word (on most chunks).
- The caption colour follows the section: dark on white sections, white on dark sections.
- Chunks break on sentence breaks and on numbers ("…" held as a chunk).

## Host
A cartoon presenter, waist-up, red shirt, green visor, in the lower corner. Gestures on each sentence start: arms crossed, a point toward the scene, both hands up, a shrug, a scales prop in the ledger section. The presenter is the only person in the reel.

## Beat map (review_notes.json, 1 fps sheet, +/- 1 s)
| Time (s) | Job | On screen |
|---|---|---|
| 0-5 | hook | the brand's logo card on dark; a 3D stack of boxes turns into the logo card; "…" caption |
| 5-19 | scale | a globe with a "…" counter; a card with a network mark; "…" |
| 19-40 | the thief and the loss | a card reader with APPROVED, then a receipt pair ("…", "…"); presenter arms crossed |
| 40-62 | checkout | a phone with a checkout screen; a card box inside a frame; the card number sent to the server; POST /orders code panel |
| 62-84 | vault and rules | server racks with a card data vault; hash strings and an AES-256 panel; "…" |
| 84-104 | retries | a phone sending the payment twice, two identical request rows with the same idempotency key |
| 104-124 | fraud check | a radar panel with a neural net diagram, "…", a stopwatch, "…", a 92% stat |
| 124-149 | the ledger | ledger rows moving $20.00 between two boxes, reconciliation card "…" and a close with the scales prop |

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Box stack turns into a logo card | 0-5 s | a 3D stack of boxes rotates and settles; the logo card lands | 3D tilt (§6) |
| Globe counter | 5-19 s | a globe with a counter that climbs to 1.9 trillion over about 2 s | Counter (§6) |
| Card slides in | 19-40 s | card and receipt pair slide in from the side | Card entrance (§6) |
| Phone checkout | 40-62 s | phone mock-up fades in at the centre, the checkout form fills | Wireframe fills in (§6) |
| Code panel typing | 40-62 s | JSON and request lines appear one by one | Typed text (§6) |
| Double request | 84-104 s | the same request row appears twice with the same key, then the rows highlight | Tags pop around a hub (§6) |
| Radar counter | 104-124 s | a percentage counter climbs to 92%; a stopwatch icon | Counter that scrambles / split-flap (§6) |
| Ledger move | 124-149 s | the $20.00 chip moves between two boxes; the reconciliation number changes | Trace with a running head (§6) |

## Transitions
- Hard cuts between most sections (9 big changes, median 6 frames).
- Background flips: a white section cut to a dark one at several points (the luma mean 90.4 shows how often the frame is light).
- One slide-through between two phone mock-ups (a short slide, not counted).

## Pacing
New thing on screen every 2.25 s (66 bursts, check.py). Quiet 69%. Effects 6 in 149 s: one every 25 s.

## Sound
- Voice: 88% active, -16.8 dB active; a steady read.
- Music: none in practice (3% active, -22 dB on the stem). Earshot's [label] beat grid is on the mix, not a bed.
- Effects: 6 kept, at 40.2, 64.8, 82.4, 113.9, 132.1 and 132.9 s. Rule-of-thumb kinds: pop 3, hit 2, click 1. Earshot labels them mostly as weak matches ("…" on two).

## Sound map (one row per effect hit; measured, kinds are estimates)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 40.17 | 1205 | click | 44.0 | Stripe | entrance / small change | no |
| 64.76 | 1943 | pop | 40.1 | one | word only | no |
| 82.36 | 2471 | pop | 30.2 | built | word only | no |
| 113.91 | 3417 | pop | 32.3 | kept | word only | no |
| 132.09 | 3963 | hit | 43.2 | Stripe | word only | no |
| 132.90 | 3987 | hit | 48.7 | one | entrance / small change | no |

Voice silences of 0.3 s or more: one (2.5 to 2.8 s, after "…"), with no effect inside. Music drops and swells: none (no drop of 12 dB or more, no swell of 6 dB or more).

Placement rules this reel follows (counts from the table; not checked by ear):
1. Six effects in 149 s, two of them 0.1 s apart at 132.1 and 132.9 s (on the word "…" and "…").
2. Effects on words and small entrances, not on the scene cuts: 0 of 10 big visual changes have a hit within 0.25 s (sound_map.md header; the big-change count there is 10, measure.md lists 9).
3. One pause in 149 s of voice (0.3 s): the voice carries the reel.

## Signature moments
1. The box stack that turns into the company logo at the start.
2. The same request row twice with the same key, then the rows highlight (the retry explained as two rows).
3. The ledger chip that moves between two boxes and the reconciliation total.

## What to copy (mechanics only) / What not to copy
Copy: short diagram scenes (one per sentence) with a single counter or chip as the proof; a presenter at the lower corner that gestures on each sentence start; the retry shown as two identical rows; the ledger shown as a moving number.
Do not copy: the company's logo, colours, card and phone art, the cartoon presenter, the code text, the scales prop, and the typography (see look.md).

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, pattern interrupt) | captured: a box stack turns into the logo card, then "…" |
| Camera (push, pull, pan, whip, shake, ramps, freeze, reverse, zoom-through) | captured: 3D tilt and slide-ins; no shake, whip, freeze or reverse found |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, blur) | captured: hard cuts; background flips; one slide between phones |
| Layout (zones, split, PiP, grids, depth, 3D, safe areas) | captured: caption band top, scene centre, presenter bottom corner |
| Type (kinetic type, labels, tickers, highlights, stickers) | captured: word captions, boxed key word, counters |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only |
| Elements (recurring components, characters, props, icons) | captured: presenter, phone mock-up, card, server rack, code panel, radar, ledger |
| Rhythm (new thing every N s, cuts on words, breathing room, silences) | captured: every 2.25 s; one 0.3 s pause |
| Sound (music, effect kinds, voice pace) | captured (machine): bed absent, six effects, voice steady |
| Story (script shape, CTA, ending, branding, description, numbers) | captured: claim, scale, the thief, checkout, vault, retry, fraud, ledger; no CTA keyword; description in source.md |

## Seen on the slow pass
The 2 fps sheet was not read for this reel (not checked). The 1 fps sheet and the strips were read.

## Not captured / uncertain
- Earshot labels the effects mostly as weak matches (two "…"); kinds are rule-of-thumb estimates; nobody listened to sfx-hits.mp3.
- Earshot's [label] is on the mix, and the stem has no bed; no tempo claimed.
- The big-change count (9) is from measure.md; check.py's count is the same 9.
- The 2 fps sheet was not read.
- Views (507K) are from the grid read, not from the API.
