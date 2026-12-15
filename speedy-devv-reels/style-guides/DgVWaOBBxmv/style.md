# Style entry: speedy_devv, reel DgVWaOBBxmv
Built 2026-12-11 from the saved reel (87.9 s, 1080x1920, 60 fps source) with rea-video, measure.py, check.py, sound_map.py, sfx_profile.py, earshot and real-sfx. Raw capture: source.md. Same creator and house style as `speedy_devv-DfwtI-Vs8NB` and the other speedy_devv entries; this entry records only what this reel adds. Look and type for this skill are in `look.md` (not for the builder).

## In one line
[label]-rendered scare-story explainer: a dark stage with a rack server, a globe and a few shaded props that swap on the words, a cartoon presenter in the lower frame, word-by-word captions with a boxed key word, big counters and stamps on the claims, and almost no music under a voice-led track.

## Numbers (measured)
| | this reel | base: sudoengineer.ai DgnUHH_siVq (check.py) |
|---|---|---|
| Length | 87.9 s | 90.2 s |
| Motion >6 levels (check.py) | **4.9%** | 2.7% |
| Motion >20 / >40 (check.py) | 2.2% / 0.9% | 1.2% / 0.7% |
| Bursts (check.py) | 34, every 5.17 s | 29, every 3.11 s |
| Big changes (check.py) | 5, median 18 frames | 9, median 1 frame |
| Quiet frames (check.py) | **62%** | 83% |
| measure.py (for the record) | motion 6.9%, 29 bursts every 3.03 s, 6 big, quiet 52.2% | |
| Picture events per 10 s (learn_style) | 6.14; median gap 0.24 s; longest 1.5 s; hook in first 2 s: yes | - |
| Effect hits | 14 kept (sfx.md, 9.6 a minute); 8 more dropped as bleed (more than 30 dB under the voice) | |
| Voice | mean -17.0 dB, active 85% of the reel, active level -16.3 dB | |
| Music stem | mean -54.3 dB, active 1% of the reel (no bed); level under the voice about 20 dB | |
| Mix | mean -17.0 dB, peak -1.2 dB, integrated -[label] (earshot) | |

Measure.py and check.py disagree on bursts and quiet frames (different detectors); the table gives both. The reference comparison above uses check.py only, as the builder does.

## Layout zones (1080x1920, from measure.py's 16 bands and frames)
| Zone | y | What |
|---|---|---|
| Caption | about 300-420 | one or two lines of small white caption, top centre; the key word sits in a thin blue-outlined box |
| Stage | about 450-1350 | the hero object: server, globe, stopwatch, log terminal, port grid; the busiest band (bands 6-9, y 720-1200 by measure.py, so the stage's core sits mid-frame) |
| Gap | about 1350-1400 | mostly still; the object's lower half and the screen lines |
| Presenter | about 1380-1920 | the cartoon host, centred, cut at the waist; never covered by the stage |
Activity per 120 px band (measure.py): 0.32 0.32 0.91 1.92 1.76 3.61 4.88 5.24 5.43 4.44 2.87 1.65 2.4 2.21 1.51 1.42 (top to bottom).

## Colour and type (recorded, not taken)
Near-black stage (#0c0c0c, 63% of pixels), a grey ramp for props, a white accent (#fcfcfc), a red accent (#e40c24) on stamps and closed ports, a blue-teal glow on the globe and the log lines. Full palette and type are in `look.md`.

## Captions (kinetic; take the mechanics, in our font and 58 px size)
- Top band, one or two short lines, 1-4 words per chunk. The spoken word is bold white; the key word sits in a thin outlined box (the same mechanic as our C1 box, moved to the top).
- Build: word by word, the chunk is on screen from its first word; unspoken words are grey. Chunk replaced in one or two frames.
- The key word is often a number or a claim word ("…", "…", "…", "…").

## Host
[label] cartoon presenter (brown hair, green visor glasses, red tee), static at the bottom, about 6 holds: pointing up, hands together, a hand to the chin, both hands on the head (when a shock lands), open palms. Mouth flaps; no walk. Never covered by stage art.

## Beat map (from the 1 fps sheet, ±1 s; rea-video shot labels merged)
| Time (s) | Job | On screen |
|---|---|---|
| 0-4 | hook: scare claim | stack of tumbling server boxes settles into one rack box; "…" |
| 4-10 | how safe on AWS | a rotating globe with lit lines, a stopwatch at 74.0, "…" |
| 10-17 | the first attack | a rack server, a sheet "…" that shatters under a red REFUSED stamp; "…" |
| 17-27 | 9,000 tries | counter 9,253 "…"; a log of sshd lines stacks up on the rack |
| 27-40 | how they find it | a pink grid of addresses; a timer 44:51; "…"; 3,758,096,384 counter |
| 40-52 | the scan | a port grid (22, 80, 443 ...) with closed ports reading closed; the presenter's hands on his head |
| 52-66 | the certificate | a white nginx page, a 12 s counter, "…", the crt.sh search |
| 66-79 | what they want | a Docker-whale stage, a crypto miner logo, "…" |
| 79-88 | the fix | a port grid with 22, 80, 443 open in green and the rest closed; "…" card |

## Kinetic moves (frame counts from measure.md and the strips at 30 fps; estimated eases)
| Move | At (s) | What happens, how many frames | Similar move |
|---|---|---|---|
| Tumbling boxes settle | 0.0 | the cluster of boxes falls into one centred box over 25 frames | new: a particle-to-hero settle (HyperFrames) |
| Globe fade-in and light lines | 4-9 | the globe grows from a small disc over about 20 frames; lines draw in one per frame | globe (new 3D wildcard) |
| Stamp slam | 10-11 | a red REFUSED stamp drops onto a sheet in 2-3 frames, then the sheet shatters into pieces over about 15 frames | `stamp()` + shatter (new) |
| Counter climb | 17-18 | 9,253 ticks up over about 1 s, landing on the spoken number | `count()` |
| Timer and count ticks | 27-40 | numbers and timers tick in place, 1-2 frames each change | `count()` |
| Port grid light-up | 40-52 | each port turns green (open) or red (closed) in 3-4 frames, one per spoken port | port grid (new, simple) |
| Vertical slide | 14.7 | the stage moves up 109 px over 58 frames (slow push) | push/slide |
| Zoom punch | 4.5, 32.6 (x0.96); 46.5 (x1.04, 10 frames) | slow push-out or push-in, no shake | camera |

## Transitions
Mostly hard swaps: 1-2 frame content changes between objects (the globe to the stopwatch, the rack to the shattered sheet). Measured big changes: 0.0 s (25 frames, settle), 14.7 s (58 frames, vertical slide 109 px), 34.4 s (7 frames, a near-total swap), 46.5 s (10 frames, zoom 1.04). A paper shatter and a stamp are the only effects that read as transitions. No flash, whip or glitch (flash 14.3 at 19.2 s is a single bright frame). Estimated kinds: hard cut for the swaps, slide for the 14.7 s move.

## Pacing
- New object or claim about every 2-3 s; bursts every 5.17 s by check.py (34 bursts), 3.03 s by measure.py (29); quiet 62% (check.py) or 52% (measure.py).

## Sound
- Voice: one narrator, 85% of the reel, mean -17.0 dB. Nine voice silences of 0.3-0.35 s, each after a claim line, none filled by an effect.
- Effects: 14 kept hits in sound-map.md (9.6 a minute, first at 0.93 s; sfx.md lists the same 14). Kinds (rule-of-thumb from sfx_profile, not listened): 5 pops, 4 clicks, 2 hits, 2 ticks, 1 riser. Median gap 3.75 s; longest gap 22.19 s (from 11.24 s to 27.54 s, the stretch where the log and the rack carry the sound).
- measure.json also lists a 70.26 s and a 41.42 s event that sfx.md dropped as bleed; they are not in the kept table and are not counted here.
- Music: no bed in practice (stem active 1%). Earshot tags funk and hip-hop on 0-27 s at weak confidence (machine tag, not a bed we can use). Its tempo estimate ([label]) and rea-video's [label] are not steady; treat as none.
- Loudness: -[label] (earshot).

## Sound map (from measure/sound-map.md; kinds are rule-of-thumb, not listened by ear)
| t (s) | frame | kind | level under the voice (dB) | word said | what happens on screen | sure? |
|---|---|---|---|---|---|---|
| 0.93 | 28 | pop | 6.7 | server | on the word only | machine only |
| 9.42 | 283 | click | 22.2 | on | small change (a card entrance) | machine only |
| 10.31 | 309 | hit | 29.8 | bots | on the word only (stamp about to land) | machine only |
| 10.42 | 313 | click | 10.8 | bots | on the word only | machine only |
| 10.73 | 322 | click | 13.2 | tried | small change | machine only |
| 11.24 | 337 | riser | 7.3 | in | on the word only | machine only |
| 27.54 | 826 | hit | 23.5 | yours | on the word only | machine only |
| 35.81 | 1074 | pop | 3.1 | came | big change (the globe to the rack) | machine only |
| 42.08 | 1262 | tick | 5.4 | a | on the word only | machine only |
| 45.76 | 1373 | click | 12.8 | bots | small change (ports) | machine only |
| 48.07 | 1442 | pop | 5.8 | money. | on the word only | machine only |
| 55.36 | 1661 | pop | 4.7 | start | small change | machine only |
| 77.55 | 2326 | pop | 7.4 | .env | on the word only | machine only |
| 81.3 | 2439 | tick | 8.4 | with | on the word only | machine only |

Voice silences of 0.3 s or more: 16.7, 27.0, 34.3, 38.75, 46.6, 61.7, 67.75, 79.4, 83.5 s (0.3-0.35 s each; music under the voice 42-48 dB; no effect inside any of them).
Music drops and swells: none (no bed).
Placement rules this reel follows (counts from the sound map):
1. Effects land on words, not on cuts: 9 of 14 hits sit on a word with no measured change; 4 on small changes; 1 on a big change.
2. No effects in the 0-9 s hook stretch except the pop on "…" at 0.93 s: the proof is spoken, not sound-led.
3. Silences are never filled: 9 of 9 voice pauses have no effect.

## Heard by earshot
Machine listening (earshot, 2026-12-11; not by ear). Tags on a separated stem are hints.
- Palette in plain words: short clicks, pops and ticks on the words, a few hard hits on the claims; a bright "…" / "…" tag on the 10.3 s hit (strongest tag, weak evidence).
- Music: funk and hip-hop tags over 0-27 s, weak; no steady beat grid.
- Sync to cuts (earshot): 14 cuts; 11 near (within 60 ms), 2 off; the sound mostly sits on words, as the measured map says.

## Signature moments
[label] counter climb to 9,253 "…", landing on the spoken number.
[label] red REFUSED stamp on a sheet that shatters under the words "…".
[label] port grid that turns open ports green one at a time, with a closing "…" state.

## What to copy (mechanics only) / What not to copy
- Copy: one hero object per beat on a dark stage; the boxed key word in the caption; counters that land on the spoken number; a stamp that lands on a claim; a port grid that lights ports one by one; voice pauses left empty.
- Don't copy: their presenter, their 3D models, their colours or type, their wording, their CTA line (the "…" card), their "…" credit line, and their sequence of attack claims.

## Dimension check
| Dimension | Status |
|---|---|
| Hook | captured: tumbling boxes settle + a "…" claim over a rack (cover: frame 0, a box cluster, caption on "…") |
| Camera | captured: slide 109 px (14.7 s), zoom 0.96 and 1.04 punches; no shake; rendered 3D objects turn |
| Transitions | captured: hard swaps (1-2 frames), slide, one shatter; no flash, whip or glitch |
| Layout | captured: caption top band, stage middle, presenter bottom |
| Type | captured: top-band captions, boxed key word, counters, REFUSED stamp, port labels |
| Look | captured by eye: dark stage, a thin vignette at the edges (estimated), no grain |
| Elements | captured: rack server, globe, stopwatch, log terminal, Docker whale, crypto logo, port grid, nginx page, certificate card, crt.sh search |
| Rhythm | captured (measured, two detectors) |
| Sound | captured by numbers; kinds machine-guessed; nobody listened |
| Story | captured: scare hook, proof counters, how the bot finds it, what it wants, the fix checklist, CTA card |

## Seen on the slow pass
The 2 fps sheet was not read frame by frame for this reel (only the 1 fps sheet and strips-0). The 1 fps sheet shows the presenter's hands changing on most claims and the rack panel sliding in from the right at 40-52 s.

## Not captured / uncertain
- Views 3.1M and likes 121,783 (yt-dlp reported likes; not read off the page); comments 568; the views are from the public grid on 2026-12-10.
- Descriptions and hashtags are in `source.md` (no hashtags in the full description).
- Sound kinds are machine guesses; nobody listened to the hits.
- rea-video's review changed 8 of 9 shots from cg_3d to code_render (by eye); whether a shot is a true 3D render or a flat code render is not settled; the stage objects look like 3D renders.
- measure.py and check.py disagree on bursts and quiet; both are given.
- The strips-1 set was not read frame by frame.
