# Style entry: speedy_devv, reel DeW3kuNM2v5
Built 2026-12-11 from the saved reel (84.5 s, 1080x1920, 30 fps, 2535 frames) with rea-video, measure.py, check.py, sfx_profile, sound_map, earshot and real-sfx. Raw capture: source.md.

## In one line
[label] explainer of how a touchscreen senses a finger: a word-synced caption over one 3D stage (glass, a wire grid, yellow charge arcs, gloved hands, a pen, a bare finger), with camera pushes and pulls through the stage, and a DM-send CTA at the end.

## Numbers (measured)
- Length 84.5 s, 2535 frames at 30 fps, 1080x1920.
- Motion above 6 levels: 10.4% (measure.py, `measure.json`); 7.3% by `check.py motion`. Above 20: 3.1% (check.py). Two methods, two numbers; both are measured.
- Bursts: 52, one every 1.62 s (measure.py). check.py counts 59 bursts, one every 2.86 s. The two counters disagree; use the one you compare with (base reference: 29, every 3.11 s).
- Big changes (`measure.md`, 15 events of the measure.py kind; 21 of them have a peak of 30% or more). check.py counts 10 big changes with a median of 17 frames. The median length of the measure.py big changes was not computed.
- Quiet frames: 53.2% (measure.py); 65% (check.py). Base reference: 83%.
- Hard cuts (1-frame changes): 7, at 4.70, 14.67, 15.90, 17.27, 31.17, 62.57 and 66.63 s.
- Flashes (luma flash 5 or more): 7; the brightest is 24.0 at 67.20 s (12 frames), then 18.0 at 72.57 s (7 frames), 11.2 at 30.13 s (5 frames).
- Effect hits kept by `sfx_profile`: 1, at 59.96 s (0.079 s long, 46.8 dB under the voice, on a word only, no picture change). Machine-heard kind: "…" (earshot, plausible, weak). Not confirmed by ear. 87 onsets were dropped as stem bleed (quieter than 30 dB under the loudest).
- Voice: active 87% of the reel; active level -16.3 dB (mean -16.9 dB). Transcript 279 words, about 198 words a minute (vtt; words.json has 284 timed words).
- Music stem: active 1% of the reel; mean -54.1 dB, active -33.9 dB; under the voice by 17.6 dB where it plays. Tempo: rea-video [label] (strength 22.4); earshot [label]. No steady beat grid (earshot pulse clarity 0.03).
- Mix: integrated -[label], true peak -0.3 dBTP (earshot), loudness range [label]; mix mean -16.9 dB, peak -0.5 dB (measure.py).
- Picture events per 10 s (real-sfx `find_moments`): 6.39; median gap 0.29 s; longest 1.4 s. Sound events 28.0 per 10 s, 23.4 of them free or music.
Numbers are measured unless marked "…".

## Layout zones (1080x1920, estimated by eye from sheet.jpg and the strips)
- Caption band: y about 300-420, top centre, one or two lines (C3 box variant, as in the sibling entry).
- Stage: y about 470-1420 (the phone or hands, the pen, the glass slab, the finger, the wire grid; full width).
- Sensor band: y about 1440-1600 (the yellow arc line with the row of coloured dots under the glass; the live counters 100, 81, 62, 84, 71 sit on it at about y 1480-1500).
- Lower strip: y about 1600-1920, dark, with small mono labels (the "…" and "…" tags in tiny type at the bottom edge).
- Hands and phones are 3D and sit in the stage; no face anywhere on screen.

## Colour and type (recorded, not taken)
Background near-black, sampled #080808 to #101018 (the dominant colour in every sampled frame; see look.md). Accents: yellow-gold arcs and keycap-like glints, blue selection outlines, a coloured sensor-dot row. Full palette and background record: look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Position: top centre (C3 box variant), y about 300-420, one or two lines, never moves while the stage moves.
- Chunking: 2 to 6 words per chunk ("…", "…", "…"). A chunk is replaced at the clause end; the next chunk starts on its first word.
- Build: the words of the chunk appear with the voice; said words stay white; the current word sits inside a blue outline box with four corner handles, the box grows to the word.
- Highlight: one key word per chunk is boxed ("…", "…", "…", "…", "…", "…", "…", "…", "…", "…").
- Entrance: no slide; the box and text appear together; handles show for a few frames (by eye).

## Host
None on screen. The "…" is spoken; there is no face, no body and no character. The hands are 3D: a gloved hand in knit-texture grey that holds the phone in most scenes, and a bare pale 3D finger that taps the glass. "…" is an answer; the hands are props, not a host.

## Beat map
| Time (s) | Job | On screen (from review_notes.json and the 1 fps sheets) |
|---|---|---|
| 0.0-8.0 | hook: the claim and the contrast | a pen tip and a bare finger over a glass slab, labels GLASS and WIRES; pen sparkle on "…"; "…" |
| 8.0-16.0 | what it measures | finger tip with yellow arcs; a 3D gloved hand holds a phone with a 7:42 lock screen; the call slide |
| 16.0-24.0 | the grid | a phone glass with a call slide, then a wire grid (ROW labels) turns into a 3D grid of crossings with white markers |
| 24.0-32.0 | charge at each crossing | yellow arcs over the crossings, a CHARGE label, a counter reads 100; a finger outline with salty-water ions (Na and Cl labels) |
| 32.0-40.0 | the finger takes charge | the finger tip nears the glass, arcs grow under it; counter row 100 to 81, 62, 84; a grid cell lights around the touch |
| 40.0-48.0 | touch and two fingers | numbered grid cells around the touch point; a pinch-to-zoom photo with a 3D hand; "…" |
| 48.0-56.0 | gloves do not conduct | a knit glove fingertip on the glass, the arcs stay flat; "…"; "…" with the 7:42 phone |
| 56.0-64.0 | rain | a gloved hand with a home-screen phone in the rain, droplets, a water drop and a puddle on the stage with arcs; "…" |
| 64.0-72.0 | conductive thread | a knit texture macro, then the conductive-thread fingertip with the arcs; "…" label; counter 71 |
| 72.0-80.0 | the call and the missing charge | the call screen with the end button tapped; "…"; "…"; a glow ring under the finger |
| 80.0-84.5 | CTA | a DM thread: a finger taps a name, "…"; the final frames show the Follow tap on the profile (by eye) |
Times from review_notes.json (by eye on the sheets); the 1-s rows match the change times in measure.md.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Caption selection box on one key word | 0.0-84.5 | box with the word, handles for a few frames (by eye) | C3 box caption (captions-and-covers.md) |
| Camera push into the grid | 20-24 | rows of crossings grow from a wide field into single crossings (by eye) | grid push (drawn object) |
| Charge arcs spread from one crossing | 24-28 | arcs grow over 10-20 frames, counter 100 (by eye) | arc burst (drawn object) |
| Finger near the glass, arc glow | 32-40 | the fingertip gets close; arcs rise under it; counter row steps 100, 81, 62, 84 (by eye) | counter row (components.md, counter) |
| Vertical push | 67.20 | 12 frames, -78 px, flash 24.0 (measured) | vertical push |
| Vertical push | 73.57 | 13 frames, -105 px, peak 47.4% (measured) | vertical push |
| Horizontal move | 23.23 | 8 frames, -72 px, peak 37.0% (measured) | horizontal slide |
| Horizontal move | 50.90 | 18 frames, +65 px, peak 50.5% (measured) | horizontal slide |
| Zoom punch | 63.80 | 8 frames, zoom x1.08, peak 39.1% (measured) | zoom punch |
| Water drop | 62-63 | drop grows and a puddle forms on the stage (by eye) | drawn object |
| Glove fingertip macro | 65-70 | knit-texture close-up, then the thread reveals the arcs (by eye) | drawn object |
| Glow ring under the finger | 79.6 | 7 frames, peak 46.5% (measured) | glow ring (drawn object) |

## Transitions
- Most scene changes are camera moves through one 3D stage (push, vertical push, horizontal slide, zoom punch), not hard cuts.
- Hard cuts: 7 one-frame changes (4.70, 14.67, 15.90, 17.27, 31.17, 62.57, 66.63 s), each inside a move or on a word.
- Flashes: 24.0 at 67.2 s (12 frames), 18.0 at 72.6 s (7 frames), 11.2 at 30.1 s (5 frames).
- No glitch, no wipe, no shatter, no morph (by eye; none found in the strips).

## Pacing
- A new thing on screen about every 1.6 s (52 bursts in 84.5 s, measure.py); every 2.9 s by check.py's count (59 bursts).
- Picture events 6.39 per 10 s; median gap 0.29 s; longest 1.4 s (real-sfx, measured).
- Quiet frames 53% (measure.py) or 65% (check.py).

## Sound
- Voice: one TTS voice (earshot tags "…" and "…" for the whole reel, machine tag). Share of reel 87%. Pace about 198 words a minute. Level -16.3 dB active.
- Silences of 0.3 s or more (sound_map.md, vocals stem, measured): 9, at 3.25, 12.40, 15.90, 30.15, 40.10, 50.95, 59.35, 65.40 and 79.60 s (each 0.3 s). Nothing fills them; the only effect hit is at 59.96 s, just after the 59.35 s pause. earshot's full-mix stop-down list (3.25, 6.00, 12.35, 15.90, 30.10 s) overlaps about half of these; the two detectors differ.
- Effect hits: 1 kept (sfx.md), 0.7 a minute. Real-sfx counts 28 sound events per 10 s, 23.4 of them free or music (the voice's own onsets). Those counts are not sound effects.
- Music bed: none in practice. Stem active 1%, mean -54.1 dB, loudest 5-second run -44.5 dB at about 35-40 s (measured; under the voice). Earshot tags funk / dubstep mood at 12.8-16.3 s and 80-84.5 s (machine tag, on the full mix). Treat as no bed.
- Loudness -[label] integrated, [label] (earshot).

## Sound map (one row per effect hit)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 59.96 | 1799 | hit (machine: "…", weak) | 46.8 | "…" (words.json timing; the sheet at 59-60 s shows "…"; the two timings disagree) | on the word only (no measured picture change) | no: machine tag only; not heard by ear |
Voice silences of 0.3 s or more: 9 (see the Sound section). Music drops: none (no bed). Music swells: none of 6 dB or more.
Placement rules this reel follows (measured, counts as stated): (1) one effect hit in the whole reel (1 of 84.5 s), so the visual is the only accent; (2) nine 0.3-s voice pauses, each after a word that ends a clause; (3) 7 one-frame hard cuts, every one inside a move or on a word; Any rule beyond these needs an ear check.

## Heard by earshot (machine listening, not by ear)
- Palette in plain words: a single dry TTS voice, very little music, no effects labelled as UI or foley except the paper and leaves rustles at 3.57 and 3.68 s (earshot, 43 dB and 47 dB prominence, on the full mix; the rustle may be part of the voice's room tone, not an effect).
- Accents: none labelled as a UI sound in the reel's own mix. Tags on the full mix at 16.23 s (paper rustle, uplifter sweep), 16.36 s (chat message pop, bubble pop) and 44.22 s (punchy impact hit, chat message pop) are the strongest non-voice tags; near-silent in the effects stem.
- Music: funk, dubstep and "…" over 12.8-16.3 s and 80-84.5 s; no music between.
- Sync to cuts (timeline.json, offset ms): 3.60 paper rustling (-31 ms), 3.77 (+83 ms), 5.17 (-27 ms), 5.87 (-92 ms), 11.87 (-12 ms, OK), 14.68 (+99 ms). Most cuts land within 100 ms of a tagged onset; this is a machine count, not a measured timing.
- Hits: 1 listed in hits-described.json, "…" top tag (plausible, 2.6 score), "…" second (weak, foley).

## Signature moments
1. The grid turning into a push through single crossings with yellow arcs (20-28 s).
2. The counter row (100, 81, 62, 84) under the finger as it nears the glass (32-40 s).
3. The gloved fingertip macro with the conductive thread lighting the glass (65-72 s).
4. The water drop on the stage with arcs under it (62 s, rain section).
5. The DM-share CTA: a finger taps a name, then the message "…" (80-84.5 s).

## What to copy (mechanics only)
- The caption that builds word by word inside one stage, with one boxed key word per chunk, top centre.
- Camera moves through one 3D stage for every change; a 1-frame hard cut only inside a move.
- A counter row that steps through numbers under the picture while the voice explains the effect (100 to 81 to 62 to 84).
- A three-line description: question, own-product domain as plain text, follow line with an emoji; no hashtags.
- A CTA that asks the viewer to send the reel to one named kind of person, with a share sheet, not a keyword.

## What not to copy
- His 3D gloved hands, bare 3D finger, glass slab, wire-grid art, pen, water drop and knit textures (look.md is the only place for them).
- The rain and water section as a standard: it is one example, not a move we use.
- The "…" and "…" labels: they are his small print, not ours.

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured: a contrast claim (a pen ignored, a finger felt) plus a question, over a still stage; no pattern interrupt beyond the pen sparkle |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured: push into the grid, vertical pushes, horizontal slides, zoom punches; no shake, no freeze, no reverse (by eye) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match) | captured: camera moves, 7 hard cuts, 3 flashes; no glitch, wipe, morph or shatter (by eye) |
| Layout (zones, split, PIP, grid, depth, 3D, safe areas) | captured: caption band, stage, sensor band, lower strip; 3D stage with depth; caption inside y 300-420 (safe area) |
| Type (kinetic, label pops, tickers, progress bars, highlights, stickers) | captured: kinetic caption with selection box; counter row (100 to 84) and the [label], less than 1 pF labels; no progress bar |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md; glow on the arcs and the glow ring (by eye) |
| Elements (recurring components, characters, mascots, props, icons) | captured: phone mock-up, counter row, DM sheet, profile, share sheet; hands as props; no character with a face |
| Rhythm (new thing every N s, cuts on beats or words, breathing room, silences) | captured: a burst every 1.6 s (measure.py) or 2.9 s (check.py); 9 voice pauses; 1 effect hit on a word |
| Sound (music, effects, voice pace and energy) | captured as machine listening and measures; effect kinds not confirmed by ear |
| Story (script shape, CTA, loop, branding, description, numbers) | captured: claim, question, mechanism in 10 steps, a rain and water section, a conductive thread, the missing charge, a DM-share CTA; description in source.md |

## Seen on the slow pass
The 1 fps sheets cover the whole reel (the scaffold's sheet.jpg stops at 55 s; two extra 1 fps sheets for 0-47 s and 48-84 s were made in the scratchpad, not in the entry). New in the slow pass: the 50-52 s "…" frame is a still photo with a 3D hand on it, not a screen recording; the 76-77 s "…" note is a small label on the sensor band, not a graph.

## Not captured / uncertain
- The review's evidence line on the 50-52 s pinch says "…"; the strip shows a still photo with a 3D hand (corrected above, not in the apply-review text).
- Effect sounds were not confirmed by ear. The one kept hit is a machine tag (microwave beep, weak). The effects stem was mostly bleed.
- Tempo: rea-video [label] (strength 22.4) and earshot [label] disagree; no steady beat grid. Treat as no bed.
- Silence lists differ between the sound map (9 pauses, vocals stem) and earshot (5 stop-downs in the first 31 s, full mix).
- Positions are estimates from the sheets (10-20 px). The counter values are read from the sheets, not measured per frame.
- The two motion counters (measure.py and check.py) differ (10.4% and 7.3% above 6; 52 and 59 bursts); both are reported, not reconciled.
- Word timings (Whisper, words.json) were not checked word by word.
- Views 18.4M come from the grid read on 2026-12-10 (not the reel page). Likes and comments from yt-dlp's API.
- Caption font: see look.md (closest free match only).
- Our own builder can copy mechanics only; no look, no type, no palette.
