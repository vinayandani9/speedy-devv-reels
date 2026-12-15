# Style entry: speedy_devv, reel DeY1g0PMFWe
Built 2026-12-11 from the saved reel (82.1 s, 1080x1920, 30 fps) with rea-video, measure.py, check.py, sound_map.py, sfx_profile.py, earshot and real-sfx. Raw capture: source.md. Same creator and house style as the other speedy_devv entries; this entry records only what this reel adds. Look and type for this skill are in `look.md` (not for the builder).

## In one line
A dark, mostly 3D explainer of one mechanism (noise cancelling): one hero object per beat (earbud, cabin window, a cutaway of the ear and its microphones) over a gold-particle field, a cartoon presenter in the lower third, word-by-word captions in the top band, and a white-background section for the fit test; the sound is the voice, with almost no effects until 52 s.

## Numbers (measured)
| | this reel | base: sudoengineer.ai DgnUHH_siVq (check.py) |
|---|---|---|
| Length | 82.1 s | 90.2 s |
| Motion >6 levels (check.py) | **9.7%** | 2.7% |
| Motion >20 / >40 (check.py) | 4.2% / 1.9% | 1.2% / 0.7% |
| Bursts (check.py) | 31, every 2.65 s | 29, every 3.11 s |
| Big changes (check.py) | 7, median 9 frames | 9, median 1 frame |
| Quiet frames (check.py) | **31%** | 83% |
| measure.py (for the record) | motion 9.7%, 31 bursts every 2.65 s, 7 big, quiet 30.8%, mean luma 56.3 | |
| Picture events per 10 s (learn_style) | 5.85; median gap 0.27 s; longest 1.5 s | - |
| Effect hits | 4 kept (2.9 a minute), first at 52.2 s; 58 dropped as bleed (sfx.md) | |
| Voice | mean -17.1 dB, active 89% of the reel, active level -16.6 dB | |
| Music stem | mean -40.9 dB, active 1% (no bed) | |
| Mix | mean -17.1 dB, peak -0.8 dB, integrated -[label] (earshot) | |

Measure.py and check.py agree on the motion total (9.7%) and differ on the quiet share (check.py 31%, measure.py 31%: they agree here) and on the big changes. The reference comparison above uses check.py only, as the builder does.

## Layout zones (1080x1920, from measure.py's 16 bands and frames)
| Zone | y | What |
|---|---|---|
| Caption | about 300-420 | one or two lines, top centre; the spoken word is bold |
| Stage | about 450-1350 | the hero object: earbud, cabin window, cutaway; the busiest bands (6-9) |
| Presenter | about 1380-1920 | the cartoon host, centred, lower third, cut at the waist |
Activity per 120 px band (measure.py): 0.2 0.21 1.11 1.98 2.65 4.64 6.23 7.22 7.2 5.7 4.56 3.18 1.88 1.85 1.56 1.52 (top to bottom).

## Colour and type (recorded, not taken)
Near-black stage (#0c0c0c, 52% of sampled pixels), a grey ramp (#242424 10%, #3c3c3c 8%), a white accent (#fcfcfc 5%) and a light grey (#e4e4e4), a red accent (#e40c24) on the presenter's shirt, gold particles on dark olive (#24240c) for the sound field, a cool blue glow on the cancel wave. Full palette and type are in `look.md`.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Top band, one or two lines, 1-4 words per chunk. The spoken word is bold and the chunk is on screen from its first word (build-ahead: unspoken words grey), replaced in one or two frames.
- Key words are technical nouns ("…", "…", "…", "…") and numbers ("…", "…", "…", "…").

## Host
[label] cartoon presenter (brown hair, green visor glasses, red tee), static in the lower third, about 8 holds: one hand up, both hands in front, pointing up, a finger to the ear, arms crossed, hands together, both hands on the head. Mouth flaps; no walk.

## Beat map (from the 1 fps sheet, ±1 s)
| Time (s) | Job | On screen |
|---|---|---|
| 0-5 | hook: the problem | two earbuds over a plane engine's noise wave; "…" |
| 5-18 | the myth | the earbud cutaway; "…"; "…" crossed out |
| 18-30 | the mechanism | the earbud with a microphone and speaker label; a cross-section with a wave |
| 30-45 | the roar | a plane window; "…" ring waves; "…" over a gold field |
| 45-58 | the numbers | a gold sound bar with 30 and 330 counters; "…" |
| 58-70 | anti-noise | the earbud with a blue cancel wave; the speaker "…"; "…" |
| 70-79 | the limit | the earbud beside a plane window and a person; a steady wave versus a voice wave |
| 79-82 | the fit + close | white background; the earbud in an ear; the fit test; the presenter points at the reader |

## Kinetic moves (frame counts from measure.py and the strips at 30 fps; estimated eases)
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Earbud slides in | 0-2 | the earbud slides in from the left over about 5 frames, then holds | slide |
| Cutaway wave | 18-30 | a sound wave draws along the cutaway over several seconds | new: line draw (HyperFrames) |
| Counter stack | 45-50 | "…" and "…" bars and counters, one at a time | counter |
| Cancel wave | 58-70 | a blue wave pulses on the speaker; the mic icon lights | new: pulse glyph |
| Slide | 13.6, 39.5, 48.5, 56.0 | 27-60 px slides in 8-12 frames (hints; by eye these are object slides, not whip pans) | slide |
| Zoom punch | 45.4 (x1.15, 11 frames) | a quick push-in on the earbud | camera |
| Background change | about 78 s | the field cross-fades from black to white over about 10 frames | cross-fade |

## Transitions
Most scene changes are 1-3 frame content swaps between objects, with a fade on the background change near 78 s (about 10 frames, estimated from the sheet). Measured big changes: 7 (median 9 frames). [label]-frame hold at 37.6 s and a 188-frame hold at 73.2 s (6.3 s of nothing moving but the mouth) are the longest still pictures. No flash, glitch or wipe; the strongest flash hint (98.8 at 64.6 s) is one bright frame, not checked by eye.

## Pacing
- New thing on screen every 2.65 s (31 bursts), quiet 31% (check.py), against 83% for the reference: a busier reel than the reference, close to our floors.

## Sound
- Voice: one narrator, 89% of the reel, mean -17.1 dB. Two voice silences of 0.3-0.35 s (2.45-2.8 s, 11.8-12.1 s), both with no effects.
- Effects: 4 kept hits (2.9 a minute), all after 52 s: 52.2 s pop on "…", 52.65 s pop, 58.34 s hit on "…", 58.44 s tick on "…". 58 hits dropped as bleed (under the voice by more than 30 dB). Nothing in the first 52 s: the voice carries the explanation alone.
- Music: no bed (stem active 1%). Earshot tags funk and hip-hop on 0-4.4 s only (weak, machine); tempo [label] by earshot (no steady grid). Treat as none.
- Loudness -[label]; true peak -0.6 dBTP (earshot).

## Sound map (from measure/sound-map.md; kinds are rule-of-thumb, not listened)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 52.2 | 1566 | pop | 44.9 | first | small change (the presenter's first new card) | machine only |
| 52.65 | 1580 | pop | 30.6 | Pro, | on the word only | machine only |
| 58.34 | 1750 | hit | 45.4 | not | on the word only | machine only |
| 58.44 | 1753 | tick | 29.3 | the | on the word only | machine only |

Voice silences of 0.3 s or more: 2.45-2.8 s (after "…"), 11.8-12.1 s (after "…"); music under the voice 40-41 dB; no effect inside either.
Music drops and swells: none (no bed).
Placement rules this reel follows (counts from the sound map):
1. No effects in the first 52 s: a 52 s voice-only stretch while the mechanism is explained (the explanation is carried by the voice and the pictures).
2. Effects, when they come, sit on words: 3 of 4 hits are on a word with no measured change.
3. Nothing fills the two voice silences.

## Heard by earshot
Machine listening (earshot, 2026-12-11; not by ear).
- Palette in plain words: a soft air whoosh and a finger squeak on glass at 52 s; a short swish and a quick swipe on 58 s; the rest is the voice.
- Music: funk and hip-hop tags on 0-4.4 s (weak); no steady beat grid.
- Sync to cuts (earshot): 29 cuts; the sound sits mostly on words, not on cuts.

## Signature moments
1. The plane window and the roar rings: the noise drawn as concentric rings over the cabin view.
2. The earbud cutaway with the two microphones labelled, then the cancel wave pulsing on the speaker.
3. The white-background fit test, the earbud in the ear, the presenter pointing at the reader.

## What to copy (mechanics only) / What not to copy
- Copy: one hero object per beat; a labelled cutaway that names each part as the voice says it; a counter and bar for a number the voice says; a voice-only stretch while the idea is explained; effects only on the words they illustrate.
- Don't copy: their presenter, their 3D objects and colours, their gold particle field, their wording, their brand references (the product name and its settings), their CTA line.

## Dimension check
| Dimension | Status |
|---|---|
| Hook | captured: two objects and a claim over the engine noise (cover: frame 0, an earbud pair over the wave; the first caption words on screen) |
| Camera | captured: zoom punch at 45.4 s (x1.15, 11 frames), slides 27-60 px (hints), no shake |
| Transitions | captured: 1-3 frame swaps, one cross-fade near 78 s; no flash, whip or glitch |
| Layout | captured: caption top band, stage middle, presenter lower third |
| Type | captured: top-band captions, bold spoken word, numeric counters, labels on the cutaway |
| Look | captured by eye: near-black stage, gold particle fields, a white background section |
| Elements | captured: earbud, cabin window, ear cutaway with mics, sound bar, wave glyphs, the fit test |
| Rhythm | captured (measured, two detectors) |
| Sound | captured by numbers; kinds machine-guessed; nobody listened |
| Story | captured: problem → myth → mechanism → roar → numbers → cancel → limit → fit test → CTA card; no steps |

## Seen on the slow pass
The 2 fps sheet was not read frame by frame for this reel (only the 1 fps sheet and strips-0). The 1 fps sheet shows the white-background section starting at about 77 s and the presenter's hands changing about every sentence.

## Not captured / uncertain
- Views 2.1M, likes 54,384 (yt-dlp; not read off the page), comments 226. Views are from the public grid on 2026-12-10.
- Hashtags: none (see source.md).
- Sound kinds are machine guesses; nobody listened to the four hits.
- rea-video's review changed 9 of 10 shots from cg_3d to code_render (by eye); the objects are rendered, so the label is right in kind but the split between 3D and flat code render is not settled.
- Earshot's tempo ([label]) and the stem's level disagree; no bed either way.
- The strips-1 set was not read frame by frame.
