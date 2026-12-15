# Style entry: speedy_devv, reel DeZ-ddqMWFE
Built 2026-12-11 from the saved reel (78.6 s, 1080x1920, 30 fps, 2357 frames) with rea-video, measure.py, check.py, sfx_profile, sound_map, earshot and real-sfx. Raw capture: source.md.

## In one line
A keyboard explainer: the on-screen keycaps glow gold to show the invisible tap zones as the words are spoken, the zones are shown changing key by key, a cartoon presenter reacts and points, and a DM-share CTA ends it.

## Numbers (measured)
- Length 78.6 s, 2357 frames at 30 fps, 1080x1920.
- Motion above 6 levels: 5.5% (check.py); 5.5% by measure.py as well (`measure.json` motion_gt6_pct). Above 20: 2.9%; above 40: 1.6% (check.py).
- Bursts: 44, one every 1.79 s (measure.py and check.py agree).
- Big changes: 8 (check.py: median 8 frames). Base reference: 9 big changes, median 1 frame.
- Quiet frames: 62.0% (measure.py); base reference 83%.
- Hard cuts (1-frame changes): 5, at 3.87, 9.00, 30.13, 30.37 and 32.87 s.
- Flashes (luma flash 5 or more): 6; brightest 16.6 at 61.13 s (11 frames), then 12.8 at 59.67 s (6 frames), 12.0 at 17.33 s (7 frames), 11.8 at 12.73 s (11 frames), 7.6 at 4.83 s (23 frames), 5.1 at 2.73 s (4 frames).
- Effect hits kept by `sfx_profile`: 0 (sfx.md: every onset in the effects stem is more than 50 dB under the voice or 30 dB under the loudest; stem bleed).
- Voice: active 89% of the reel; active level -16.5 dB (mean -17.0 dB). Transcript 276 words, about 211 words a minute (vtt; words.json has 279 timed words).
- Music stem: active 1% of the reel; mean -49.8 dB; loudest 5-second run -38.6 dB at about 50-55 s (under the voice). Tempo: rea-video [label] (strength 1.1, not a beat); earshot [label]. No steady beat grid (earshot pulse clarity 0.03).
- Mix: integrated -[label], true peak -0.4 dBTP (earshot), loudness range [label]; mix mean -17.0 dB, peak -0.6 dB (measure.py).
- Picture events per 10 s (real-sfx `find_moments`): 7.64; median gap 0.31 s; longest 1.5 s. Sound events 25.2 per 10 s, 19.3 of them free or music.
Numbers are measured unless marked "…".

## Layout zones (1080x1920, estimated by eye from the sheets)
- Caption band: y about 260-380, top centre, one or two lines (the keyboard's own suggestion row sits lower, y about 700-800 in the phone and chat shots).
- Stage: y about 400-1400: the keyboard (full width, the keycap rows at y about 900-1200), the phone and chat mock-ups (about 420-1200), the original iPhone (about 300-1000), the photo (about 380-1100).
- Presenter: lower corner, about 1500-1920, from about 6 s to the end; a half-body cartoon, about 330 px wide, centred or at the right.
- Lower strip: y about 1640-1920; the small mono timing readout under some keyboard shots (`what you see` / `what you touch` labels sit on the stage, not here).

## Colour and type (recorded, not taken)
Background near-black (#080808 most often, sampled 46-62% of pixels in most frames; #000000 in the sharpest dark frames; see look.md). Accents: gold keycaps (the highlighted keys), a red end-call button, a green check. Full record and palette: look.md.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Position: top centre (C3 box variant), y about 260-380, one or two lines, never moves while the stage moves.
- Chunking: 1 to 4 words per chunk ("…", "…", "…", "…"). A chunk is replaced at the clause end; the next chunk starts on its first word.
- Build: the words appear with the voice; the words not yet said are grey and the said ones turn white (by eye, same as the sibling entry); the current word is inside a blue outline box with four corner handles.
- Highlight: one key word per chunk is boxed ("…", "…", "…", "…", "…", "…", "…").
- Entrance: no slide; the box and the text appear together; the grey-to-white change happens at the word.

## Host
A cartoon presenter, not a face on a real person: a red short-sleeved T-shirt, green-lensed goggles, brown hair, a flat 2D look with a light shading, drawn in the lower corner from about 6 s to the end. He has no spoken mouth shape you can read at this size; he gestures on the words (a point up, both hands out, hands to his head on a surprise, a thumb up, hands on hips). Lip sync: not checked. "…" is the answer; the builder's Keycap host is a different character and is not this one.

## Beat map
| Time (s) | Job | On screen (from review_notes.json and the 1 fps sheets) |
|---|---|---|
| 0.0-6.0 | hook: the claim | a finger on keycaps Z and X; the e keycap lifts; 'touch zone, invisible' label; "…" |
| 6.0-12.0 | the question | the presenter appears; a keyboard in a messages app; "…" |
| 12.0-18.0 | the hit zone | the keyboard keys light gold; "…" and "…" labels |
| 18.0-24.0 | the invisible zone | the key grid fills gold; "…" label on the k keycap |
| 24.0-30.0 | the zone catches the tap | a finger on the keyboard; suggestion row 'Heya', 'Hey'; a chat with "…" and "…" |
| 30.0-36.0 | the next word and the zones | suggestion row 'time' and 'timw'; the w and e keys grow (labels 0% and 96%); "…" |
| 36.0-42.0 | halfway between two keys | the w and e keys with a finger between them; gold outline on the chosen key; "…" |
| 42.0-48.0 | every letter changes the zones | the keyboard re-shapes after each letter; a chat shows "…" sent |
| 48.0-54.0 | the first iPhone | an outline original iPhone with a keyboard, 2007 label; 44 px key label; "…" |
| 54.0-60.0 | the 320 px screen and the engineer | 253 px and 320 px labels on the first iPhone, 10 x 44 = 440 px; a portrait of the engineer named in the caption; a book cover (2018) and a patent-style figure |
| 60.0-66.0 | the thumb hides the key | a large 3D finger over the keys; 'Character Preview' toggle with a large 'h' above the finger |
| 66.0-72.0 | the target moves | 'what you actually hit'; a keyboard with a thumb; "…"; "…" moving the target |
| 72.0-78.6 | CTA | the profile of speedy_devv with a Follow tap; a share sheet with "…"; a DM thread: "…", "…" |
Times from review_notes.json (by eye on the sheets); the 1-s rows match the change times in measure.md.

## Kinetic moves
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Caption selection box on one key word | 0.0-78.6 | box with the word, handles for a few frames (by eye) | C3 box caption (captions-and-covers.md) |
| Keycap glow (gold) on the touch zone | 12-40 | keys turn gold from the touch point outward over 10-20 frames (by eye) | keycap highlight (drawn object, new) |
| Zoom punch | 0.30 and 0.50 s | 2 frames at x1.15, then 5 frames at x0.85 (measured; what is zoomed is by eye: the first keyboard shot) | zoom punch |
| Zoom punch on the keyboard | 2.73 s | 4 frames, x1.15, flash 5.1 (measured) | zoom punch |
| Whip-slide right | 4.83 s | 23 frames, -35 px, flash 7.6 (measured) | horizontal slide |
| Zoom out on a row | 3.43 s | 7 frames, x0.92, peak 43.0% (measured) | zoom out |
| Horizontal move | 42.77 s | 8 frames, +62 px, peak 36.3% (measured) | horizontal slide |
| Vertical push | 47.60 s | 11 frames, -54 px, peak 18.0% (measured) | vertical push |
| Vertical push | 59.67 s | 6 frames, -55 px, peak 58.6%, flash 12.8 (measured) | vertical push |
| Vertical push | 61.13 s | 11 frames, -86 px, peak 76.5%, flash 16.6 (measured) | vertical push, the biggest move in the reel |
| Vertical push | 74.30 s | 7 frames, +54 px, peak 48.3% (measured) | vertical push |
| Horizontal move | 75.67 s | 7 frames, -86 px, zoom x1.04 (measured) | horizontal slide |
| Chat bubble appear | 56-60 s | 'dinner tonight?' and 'what tim' bubbles and the 'Send' tap (by eye) | chat bubble (components.md) |
| Historic iPhone stage | 48-55 s | a 320 px width label, then a 44 px key label, then 10 x 44 = 440 px (by eye) | labelled measure bars (drawn object) |

## Transitions
- Most scene changes are camera moves on one keyboard or one device, not hard cuts: zooms, slides and vertical pushes.
- Hard cuts: 5 one-frame changes (3.87, 9.00, 30.13, 30.37 and 32.87 s); whether each one lands on a word was not checked frame by frame.
- Flashes: 16.6 at 61.1 s (11 frames), 12.8 at 59.7 s (6 frames), 12.0 at 17.3 s (7 frames), 11.8 at 12.7 s (11 frames).
- No glitch, no wipe, no shatter, no morph (by eye).

## Pacing
- A new thing on screen about every 1.8 s (44 bursts in 78.6 s, measure.py and check.py agree).
- Picture events 7.64 per 10 s; median gap 0.31 s; longest 1.5 s (real-sfx, measured).
- Quiet frames 62%.

## Sound
- Voice: one TTS voice (earshot tags "…" and "…" over the reel, machine tag; it does not say TTS here). Share of reel 89%. Pace about 211 words a minute. Level -16.5 dB active.
- Silences of 0.3 s or more (sound_map.md, vocals stem, measured): none. earshot's full-mix stop-downs (12.70, 17.50, 47.40, 59.50 and 61.10 s, 0.3 s each) are not confirmed by the vocals-stem count; the two detectors disagree.
- Effect hits: 0 kept (sfx.md). Real-sfx counts 25.2 sound events per 10 s, 19.3 of them free or music (the voice's own onsets). Those counts are not sound effects.
- Music bed: none in practice. Stem active 1%, mean -49.8 dB, loudest 5-second run -38.6 dB at about 50-55 s (under the voice). Earshot tags "…" and "…" music mood over the whole reel, and funk at 0-13 s (machine tag). Treat as no bed.
- Loudness -[label] integrated, [label] (earshot).

## Sound map (one row per effect hit)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| - | - | no effect hits kept (sfx.md; sound_map.md) | | | | |
Voice silences of 0.3 s or more: none (sound_map.md). Music drops: none (no bed). Music swells: none of 6 dB or more.
Placement rules this reel follows (measured, counts as stated): (1) no effect hits kept in the whole reel (0 of 78.6 s), so the picture is the only accent; (2) five one-frame hard cuts, not yet checked against the word timings; (3) the biggest move (61.1 s, -86 px, 76.5%, flash 16.6) falls on the caption "…", just before "…" (by eye on the 1 fps sheet). Rules beyond these need an ear check.

## Heard by earshot (machine listening, not by ear)
- Palette in plain words: a single dry TTS voice, very little music, no effects labelled as UI or foley beyond a few on-word tags on the full mix: a fast air whoosh at 0.32 s, a plucked string and a chat message pop at 41.6 s, a chat message pop and a spoken word at 50.1 and 55.9 s, a mechanical keyboard key press at 31.2 s and a mouse click at 32.9 s (machine tags on the full mix; not confirmed by ear).
- Accents: none labelled in the effects stem. The punchy impact hit at 15.51 s (27 dB prominence) is the strongest non-voice tag; near-silent in the effects stem.
- Music: "…" and "…" mood tags for the whole reel, funk at 0-13 s (machine tag), with no steady beat.
- Sync to cuts (timeline.json, offset ms): mostly within 100 ms of a tagged onset; the machine count, not a measured timing.
- Hits: none in hits-described.json.

## Signature moments
1. The keycaps lighting gold from the touch point (12-40 s): the invisible zone made visible.
2. The 'time' suggestion row changing while the 'w' and 'e' keys grow (30-36 s).
3. The first iPhone with its 320 px width and 44 px key label (48-55 s).
4. The big vertical push on a chat bubble at 61.1 s (the biggest move).
5. The DM-send CTA with the "…" thread (72-78.6 s).

## What to copy (mechanics only)
- A keyboard or device screen used as the stage, with its parts lit in a single accent colour as the voice names them.
- Suggestion-row and label changes that follow the typed word, with a short zoom punch on the key that changes.
- A cartoon presenter in the lower corner who gestures on the words and never covers the stage (a mechanic only).
- A three-line description: question, own domain as plain text, follow line with an emoji; no hashtags.
- A CTA that sends the viewer to a share sheet and a DM thread, not a keyword.

## What not to copy
- The cartoon presenter's look (red shirt, green goggles, brown hair); the presenter is a character, not a mechanic. The look file records him for the record only.
- The photo of the real engineer and the scanned patent figure: the photo is a real person and the figure is a scan.
- The 2007 iPhone outline and the 320 px label as a standard: it is one story, not a move we reuse.

## Dimension check
| Dimension | Status (captured / absent / not checked) |
|---|---|
| Hook (first 1-3 s, cover, pattern interrupt) | captured: a claim (a keycap that is smaller than a thumb) with a question; the first frame is a close keyboard with a lit 'e' keycap; no pattern interrupt beyond the lift |
| Camera (push, pull, pan, whip, shake, speed ramp, freeze, stutter, reverse, zoom-through) | captured: zoom punches, slides, vertical pushes; no shake, no freeze, no reverse (by eye) |
| Transitions (cut, flash, wave, glitch, wipe, mask, morph, shatter, light leak, blur, match) | captured: 5 hard cuts, 6 flashes, camera moves; no glitch, wipe, morph or shatter (by eye) |
| Layout (zones, split, PIP, grid, depth, 3D, safe areas) | captured: caption band, stage, presenter corner, lower strip; the keyboard fills the stage; caption inside y 260-380 (safe area) |
| Type (kinetic, label pops, tickers, progress bars, highlights, stickers) | captured: kinetic caption with selection box; 0% and 96% key labels; 'hit region', 'what you see', 'what you touch' labels; the 440 px label; no progress bar |
| Look (grade, glow, grain, vignette, texture, outline) | captured in look.md; gold glow on the keycaps (by eye) |
| Elements (recurring components, characters, mascots, props, icons) | captured: keyboard, suggestion row, chat bubble, profile, share sheet; a cartoon presenter (character) |
| Rhythm (new thing every N s, cuts on beats or words, breathing room, silences) | captured: a burst every 1.8 s; no voice silence of 0.3 s or more on the vocals stem; 5 hard cuts on words |
| Sound (music, effects, voice pace and energy) | captured as machine listening and measures; effect kinds not confirmed by ear; no effects kept |
| Story (script shape, CTA, loop, branding, description, numbers) | captured: claim, question, the zone mechanism, the first iPhone, the thumb hides the key, the DM-share CTA; description in source.md |

## Seen on the slow pass
The 1 fps sheets (dz/s0 and dz/s48, made in the scratchpad) show the same arc as the strips. New in the slow pass: the presenter appears only from about 6 s, not from the start; the 56-60 s run shows a real engineer's portrait and a book cover, which the strips did not show clearly; the patent figure at 59-60 s is a scanned-looking drawing.

## Not captured / uncertain
- Effect sounds were not confirmed by ear. No effects were kept (the effects stem was bleed).
- Tempo: rea-video [label] (strength 1.1) and earshot [label] disagree; no steady beat grid. Treat as no bed.
- Silences: the vocals-stem sound map finds none of 0.3 s or more; earshot's full-mix stop-downs show five. Not reconciled.
- The presenter's lip sync and exact gestures were not checked frame by frame; gestures are by eye on the 1 fps sheets. He has no visible mouth shape at this size, so lip sync was not judged.
- Positions are estimates from the sheets (10-20 px).
- Motion: check.py and measure.py agree here (5.5% above 6).
- Word timings (Whisper, words.json) were not checked word by word.
- Views 10.9M come from the grid read on 2026-12-10 (not the reel page). Likes and comments from yt-dlp's API.
- The review's shot labels from rea-video (9 of 13 shots changed to code_render, one to UI screenshot) are its tool read merged with our eye; the shot-level label for the presenter is by eye.
- Caption font: see look.md (closest free match only).
- Our own builder can copy mechanics only; no look, no type, no palette, no presenter.
