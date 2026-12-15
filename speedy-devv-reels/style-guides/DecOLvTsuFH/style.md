# Style entry: speedy_devv, reel DecOLvTsuFH
Built 2026-12-11 from the saved reel (89.9 s, 1080x1920, 30 fps in the measure, 60 fps in earshot) with rea-video and measure.py. Raw capture: source.md. Full look (background, type, palette, character) is in look.md, not here.
Same creator and house style as DgSLa9rh9Y3 and DfrdxmWMhY4 (cartoon host, word captions on the top band with a boxed key word, rendered product and cutaway shots). This reel differs in two ways: it has almost no effects layer and no music bed, and it alternates light and dark scenes.

## In one line
[label]-second battery explainer: a charger and laptop product render, a battery cutaway with looping ion animation, heat and charge-state renders, then a settings screen; the voice and captions carry the claims, the scene changes are slides, pushes and flashes, and the reel has almost no effects.

## Numbers (measured)
- Length 89.9 s; 2,697 frames at 30 fps (measure.py). Motion above 6 levels: 10.2% of frames (check.py; base reference 2.7%). Mean luma 121 (the reel is bright on about half its frames).
- Bursts (check.py): 44, one every 2.04 s (base: 29, every 3.11 s). Big changes: 27, median 7 frames (base: 9, median 1). Quiet frames: 44% (base 83%). measure.py agrees: 44 bursts, 27 big, 44.3% quiet.
- Changes by kind (measure.md table, 44 rows): vertical slides 7 (+106 and -113 px as a pair at 7.2 and 7.7 s; +51 at 15.4 s; -88 at 34.4 s with zoom x0.92; -72 at 39.8 s; -77 at 67.1 s; one at 83.3 s); horizontal whips 4 (+203 px over 5 frames at 24.3 s; -33 px at 2.27 s; -32 px at 29.7 s and 41.0 s); flashes 5 (30.8 s, 41.9 s with a -88, -83 px jump, 46.2 s with zoom x1.15, 48.1 s); zooms 4 (x0.92 at 34.4 s, x1.15 at 46.2 s, x0.85 at 64.6 s, x1.04 at 65.8 s); the rest are content changes of 1 to 13 frames.
- Words: 324 (Whisper timings in measure/words.json), about 216 a minute over 89.9 s. Voice active 90% of the reel, mean -17.0 dB, active -16.6 dB (vocals stem).
- Effects: 4 hits kept (sfx.md; sound-map.md), 2.7 a minute, all in one 2-second cluster at 61.8 to 63.1 s on "…" and "…". Their levels are 40 to 48 dB under the voice (peak -54 to -62 dBFS). The stem had about 30 candidate onsets before the voice-bleed filter (sfx.md says 85 quieter than 30 dB under the loudest were dropped as bleed), so the effects layer is effectively empty. First hit at 61.78 s; the longest gap between hits is 61.78 s (the whole reel before the cluster).
- Music stem: active 2% of the reel (mean -47.1 dB, active -31.4 dB). No bed. Level per 5 s from -41 to -60 dB. Earshot tags funk, rock and dubstep on sections, but the stem says the bed is almost silent: the tags are not trusted here (see Sound).
- Mix: mean -17.0 dB, peak -0.8 dBFS (measure.py). earshot: -[label] integrated, true peak -0.5 dBTP (codec overshoot on decoded audio), [label].
- Silences: earshot finds drops at 3.45 s (0.3 s), 79.65 s (0.5 s) and 83.55 s (0.3 s); the quiet tail is 0.7 s.

## Layout zones (1080x1920, by eye from the 1 fps sheet, about +/- 50 px)
- Caption band, y about 300-420: word chunks of 1 to 3 words, centred, one line at a time (estimated; the same band as the other two reels in this batch).
- Stage, y about 420-1400: the charger and laptop renders, the battery cutaway, the heat renders, the settings screens.
- Host, y about 1450-1920: the cartoon host in the lower third. Absent for the first ~4 s, then in most frames.
- Instagram UI safe areas: not checked.

## Colour and type (recorded for the record only)
Scenes switch between a light ground (white and grey, about half the frames) and a black ground with warm amber and red battery renders. Captions are white on black and dark on white, with the key word boxed. Full detail in look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Word-by-word build on the voice: words.json gives each start and end (324 words, 0.1 to 0.9 s each). Words line up within about 50 ms of the spoken word.
- Chunks of 1 to 3 words, centred, replaced at the phrase end. Numbers and labels go on the render ("…", "…"), not as captions.
- The key word sits in a box (the box's look is in look.md); the rest is plain text (estimated).
- Sentence case, with a few capitals on the screen labels ("…", "…", "…") and on the settings graphs.

## Host
- The same cartoon 3D figure as the other two reels (red shirt, green visor glasses), in the lower third on a fixed camera.
- Moves: a hand to the head on "…", both hands out on "…", a thumbs-up on "…", a finger point on the settings lines. Head and mouth by eye only; no lip-sync tool was run.
- Absent for the first ~4 s, then in most frames. "…" is not the answer.

## Beat map
| Time (s) | Job | On screen | from word timings + 1 fps sheet |
|---|---|---|---|
| 0.0-3.5 | the hook: the habit and the damage | charger plugged into a laptop render, then a cracking laptop render; caption "…" | measured change at 1.3 s (8 frames), whip -33 px at 2.27 s (3 frames) |
| 3.5-7.0 | the correction | a laptop on white; the exploded laptop; caption "…" | measured push at 7.2 s (+106 px) and 7.7 s (-113 px), 13 and 11 frames |
| 7.0-13.0 | the promise: how it works | exploded laptop with a cutaway battery; caption "…" | measured push at 15.4 s (+51 px, 22 frames) |
| 13.0-24.0 | the mechanism: ions and electrons | battery cutaway with anode and cathode labels, ions moving; laptop on the cell | measured whip +203 px at 24.3 s (5 frames) |
| 24.0-37.0 | the messy part: lithium and the crust | ion chemistry; lithium grabbed on the anode; the crust grows | measured flash at 30.8 s (21 frames, bright 21.5), push -88 px at 34.4 s with zoom x0.92 |
| 37.0-48.0 | heat | red heat renders with [label] on a gauge, duvet with fans covered | measured whip -32 px at 41.0 s; flash 41.9 s (29 frames, bright 49.6); flash 46.2 s with zoom 1.15 |
| 48.0-62.0 | extremes: zero and a hundred | charge-state renders; ions crammed on one side; the damage speeds up | measured flash at 48.1 s (25.6), zoom x0.85 at 64.6 s |
| 62.0-75.0 | always on the charger | laptop on a desk, sits at 100% all day; the newest laptops stop near 80% | measured change at 61.2 s, 65.8 s (zoom x1.04), vertical -77 px at 67.1 s |
| 75.0-90.0 | the settings and the friend | macOS battery graph screens, PC battery app; "…" | measured change at 70.3 s; vertical -77 px at 67.1 s (see the measure table) |

## Hook (first 0-5 s)
Measured from `measure/words.json` (word start-end, seconds) and the measure.md change table (30 fps frames). What is on screen per word is by eye (1 fps sheet and strips), marked estimated where noted.

| word | start-end (s) | on screen |
|---|---|---|
| word 1 | 0.00-2.00 | a charger and a laptop render; the first change at 1.3 s (8 frames) |
| word 2 | 2.00-3.00 | the plug slides in on the laptop's port; whip -33 px at 2.27 s (3 frames, peak 52%) |
| word 3 | 3.00-3.60 | the laptop cracks (cracks spread across the lid, estimated from the strips) |
| word 4 | 3.90-4.30 | the correction card on white; the host appears (estimated, first frame with the host ~4 s) |
| word 5 | 4.30-5.20 | the laptop slides into view (measured change at 5.9 s on the sheet strips, estimated) |

Moves and cuts, 0-5 s (frame counts at 30 fps, from measure.md): 1.30 (8 frames, look change); 2.27 (3 frames, whip -33 px, peak 52%). No effect hits in 0-5 s (the first hit is at 61.78 s). The hook is voice, one render and a whip; the first pattern interrupt is the whip.

Pattern: the hook runs on voice and picture only, with no effects at all.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Plug slide | 0-3 | the charger plug slides into the laptop port over the words "…" (strips-0, estimated) | slide (estimated kit piece: a push) |
| Crack spread | 3-4 | cracks branch across the laptop lid over "…" (strips-0) | new piece (not in the kit) |
| Exploded layer | 7-13 | the laptop comes apart into layers; the battery cutaway appears | drawn object (components.md) |
| Ion animation | 13-37 | ions move across the separator on loops; the anode and cathode labels stay fixed | new piece (procedural loop, not in the kit) |
| Charge-state render | 48-62 | the battery fills to one side for zero and to the other for a hundred percent | new piece (state render) |
| Heat gauge | 37-48 | a gauge reads [label] and then rises; the heat renders warm up | counter (components.md) |
| Settings screens | 75-90 | a macOS-style battery graph and a PC battery app screen, with a bar that drops and rises | drawn UI (components.md realistic mock-ups) |
| Zoom x0.85 | 64.6 (6 frames, see measure) | a slow pull on the charger card | camera |

## Transitions
- Hard cuts (1 to 3 frames): most of the 44 rows.
- Whips: +203 px (24.3 s, 5 frames); -33 px (2.27 s); -32 px (29.7 s and 41.0 s).
- Vertical slides: +106 and -113 px as a pair (7.2 and 7.7 s); +51 (15.4 s); -88 with zoom x0.92 (34.4 s); -72 (39.8 s); -77 (67.1 s).
- Flashes: 30.8 s (21.5), 41.9 s (49.6, 29 frames, with a -88, -83 px jump), 46.2 s (with zoom x1.15), 48.1 s (25.6).
- Fades between light and dark scenes (estimated from strips-0): a dark scene fades to white over about 5 frames at 14.9 to 20 s and at 47 to 49 s.
- No glitch, wipe, shatter, morph or blur seen in the measurements (checked by eye on strips-0).

## Pacing
- Picture moments (find_moments.py --fine --max 0): 143 moments, 16.1 per 10 s. Median gap 0.53 s, 90th-percentile gap 1.23 s, longest 2.77 s (about 19.5 s, between the lines on the battery being at zero and the plug-in). First moment 0.53 s; moments in the first 2 s: 3.
- Measure.py bursts: one every 2.04 s; check.py: one every 2.04 s (same detector).

|---|---|---|
| picture moments (count / 10 s) | 143 (16.1 / 10 s) | 191 (21.9 / 10 s) |
| median gap between picture moments | 0.53 s | 0.40 s |
| 90th-percentile gap | 1.23 s | 0.83 s |
| longest gap | 2.77 s (about 19.5 s) | 1.03 s |
| first moment | 0.53 s | 0.03 s |
| moments in the first 2 s | 3 | 5 |



## Sound
- Voice: one voice-over, the host reads the lines; earshot tags "…" and "…" (machine-heard, not confirmed by ear). Voice active 90%, active level -16.6 dB. About 216 words a minute (Whisper timings).
- Effects: 4 hits kept (61.78, 62.34, 62.77, 63.09 s), all pops or a hit, 40 to 48 dB under the voice; the other candidate onsets in the stem (about 30) were voice bleed. No effects in 0 to 61.7 s. Kinds (rule-of-thumb from sfx.md): hit 1, pop 3.
- Music: no bed. Stem active 2% of the reel. earshot's section tags (funk, rock with electric guitars, dubstep, hip hop beat with heavy bass, confident and cool music) disagree with the stem and are not trusted. rea-video's read of [label] "…" is also not trusted (the stem is near silent). Tempo not measured (measure.py [label] strength 8.0 on a 2% stem; earshot finds no steady beat grid, pulse clarity 0.03).
- Voice gaps (earshot): 3.45 s (0.3 s), 79.65 s (0.5 s), 83.55 s (0.3 s).

## Sound map (one row per effect hit; the kinds are rule-of-thumb guesses from measure/sfx.md; nobody has listened yet)
Columns as in measure/sound-map.md: t, frame, kind (guess), level under the voice (dB), the word said, the moment (measured), the measured change, the beat (reviewer, if any). The full profile of each hit is in measure/sfx.md.

| t (s) | frame | kind | level under the voice (dB) | word | moment | measured change | beat (reviewer) |
|---|---|---|---|---|---|---|---|
| 61.78 | 1853 | hit | 48.4 | if | on the word only (no measured change) | - | - |
| 62.34 | 1870 | pop | 44.1 | on | on the word only (no measured change) | - | - |
| 62.77 | 1883 | pop | 40.6 | charger | on the word only (no measured change) | - | - |
| 63.09 | 1893 | pop | 43.7 | sits | on the word only (no measured change) | - | - |

Placement rules this reel follows (counted):
1. Almost no effects: 4 hits in 89.9 s, all in one 2-second cluster (61.8-63.1 s, 40 to 48 dB under the voice). The reel is voice and picture.
2. The cluster lands on the words "…", "…", "…": the one place the claim is about a number the viewer can picture.
3. No effect on any of the 27 big changes (sound-map: 0 of 27 big changes have a hit within 0.25 s).
4. The first 61.7 s carry no effects at all; the longest gap is the whole stretch before the cluster.

## Signature moments
1. The charger plug sliding into the laptop render over the first line.
2. The cracking lid render on "…".
3. The battery cutaway with the anode and cathode labels, the ion loop, and the duvet-and-fans frame.
4. The charge-state render with the ions crammed on one side for "…".
5. The settings screen with a battery graph that drops and rises, for the close.

## What to copy (mechanics only)
- A bold opening line over a product render, then a whip into the correction card.
- A cutaway that explains by motion: a looping ion or particle animation with fixed labels.
- Changes done as slides and pushes, with a flash on the heavy words, and no effect layer at all when the voice carries the reel.
- A settings close: a screen grab (or a drawn mock-up) showing the fix, then the friend line.

## What not to copy
- Their characters (the cartoon host), their renders (the laptop and battery designs), their colours and type, their numbers and battery claims, their settings screenshots, the tool credit line in the description.
- Their script's specific words and the friend line.

## Dimension check
| Dimension | Status |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured (measured 0-3.5 s; cover by eye: the charger plug and laptop render; the pattern interrupt is the whip at 2.27 s) |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured (whips 4, vertical slides 7, flashes 5, zooms 4 (0.85, 0.92, 1.04, 1.15); no shake, ramp, reverse) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match cut) | captured (hard cuts, whips, slides, flashes, light-to-dark fades; the others absent, looked on strips) |
| Layout (zones, split, PiP, grid, depth, 3D, safe areas) | captured (zones estimated by eye; full-frame renders with the host in the lower third; safe area not checked) |
| Type (kinetic, label pops, tickers, progress, highlight, stickers) | captured (word captions, boxed key word, a heat gauge number, settings bars; no sticker seen) |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md only (not in this entry) |
| Elements (components, characters, mascots, props, icons) | captured (host, charger, laptop, battery cutaway, heat gauge, settings screens) |
| Rhythm (new thing every N s, cuts on beats or words, silences) | captured (picture moments 16.1 per 10 s; median gap 0.53 s; cuts on words; 3 voice gaps; no beat grid) |
| Sound (music, effects, voice pace and energy) | captured (no bed; 4 effect hits in 90 s; about 216 words a minute; voice machine-tagged as synthetic) |
| Story (script shape, CTA, loop, branding, description, numbers) | captured (habit, damage, correction, how it works, mechanism, heat, extremes, always-on, settings, the friend; description: question line, tool credit, follow line; no hashtags) |

## Seen on the slow pass
The 2 fps sheet and strips-0 agree on the first 14 s: the plug slide and the crack spread are the two picture beats on "…" and "…". Nothing new beyond the strips was recorded (the slow pass was not read for every second).

## Not captured / uncertain
- Views 3.7M (grid, 2026-12-10, read by eye on the grid), not checked against the page.
- Likes 67,860 and comments 183: Instagram API numbers via yt-dlp, not read off the page. Sends and shares: not captured.
- The look is rendered 3D (rea-video review: 3D render 100% after the merge; a UI screenshot (9.0 s) and a screen recording (6.2 s) also found in the mix). The machine read is by eye; not confirmed.
- Machine-heard kinds for the 4 hits are guesses; nobody has listened to them (sfx-hits.mp3 and music-stem.mp3 are in measure/).
- The effects layer is near-empty; the 30 dropped stem onsets are voice bleed by the sfx.md filter. The filter was not checked by ear.
- Music: no bed measured; earshot's and rea-video's music tags conflict with the stem and are not trusted.
- Tempo: not measured.
- Voice: synthetic by the machine tag only; not confirmed.
- The battery claims and the settings claims are the script's and were not checked against any source.
- Caption and label placements: estimated by eye from the sheets; no pixel measurement of the caption font size.
- Not checked: Instagram UI safe areas; the description on a phone (what shows before "…").
