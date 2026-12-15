# Look: speedy_devv, reel DgVWaOBBxmv (for this skill only)

Written 2026-12-11 for this skill, which recreates this creator's look from scratch.md. The skill never ships this creator's characters, footage or art; this record describes them so a new look can be made in a different style.

How sampled: colour values from 12 frames (1, 5, 9, 14, 20, 28, 35, 42, 50, 58, 66, 75 s), scaled to 216x384 with ffmpeg as rgb24, binned to 24 levels (each hex is a bin centre, about plus or minus 12 per channel). Pixel shares are of all sampled pixels. Type and sizes by eye from the 1 fps sheet and the strips; sizes are estimates at 1080x1920 (about plus or minus 20%).

## Background
- Ground: near-black, #0c0c0c (about 63% of sampled pixels). Flat, no grid, no gradient fill on the stage.
- Faint cool glow: blue-teal and blue-black tints (#0c0c24, #0c2424, #24243c) on the globe, the lines and the log panels, about 2-6% of pixels in a frame.
- Light vignette at the edges (estimated by eye).
- Grain: none seen.

## Type
- Caption: bold grotesque sans, white (#fcfcfc), about 60 px (estimated), sentence case, tight tracking. A thin white outline or shadow (estimated). Two lines at most, set in the top band.
- Key word: a thin outlined box (blue-grey outline, about 1-2 px), white text inside; box corners square-ish (estimated).
- Counters: big bold white numerals, about 110-140 px for the hero number (estimated), with a small grey caption under them.
- Stamps: red (#e40c24) outlined block capitals, rotated a few degrees, in a bold sans (estimated 40-60 px).
- Log and terminal text: a small monospaced face in grey and red (estimated 18-24 px), inside dark panels.
- Closest free match for the caption face: a bold neo-grotesque (reasoning: straight terminals, plain geometric forms; not verified against the real font, which is not identified). For the log face, a free mono such as IBM Plex Mono or JetBrains Mono.
- Case: captions sentence case; stamps and labels all caps; numbers as digits.

## Palette (sampled, bins of 24; share of pixels)
| Role | Hex (approx.) | Share / where |
|---|---|---|
| Ink | #0c0c0c | 62.6%, the stage |
| Dark grey | #242424 | 6.1%, panels and props |
| Mid grey | #3c3c3c, #545454 | 1.6% and 0.9%, prop edges |
| Light grey | #6c6c6c, #e4e4e4 | under 1%, UI text |
| White | #fcfcfc | 11.2%, captions and counters (the largest light value) |
| Stamp red | #e40c24, #e42424 | 1.3% and 0.4%, stamps and closed ports |
| Blue-black | #0c0c24, #24243c | 2.5% and 0.9%, the globe and the dark log panel |
| Teal-black | #0c2424, #243c3c | 1.9% and 0.7%, glow on lines |
| Skin, lit | #fcccb4, #fccc9c | about 0.5% each, presenter face |
| Visor green | about #20c070 (by eye) | presenter visor, lit |
| Shirt red | #e40c24 (same red as the stamp) | presenter tee |
| Hair brown | about #6c4424 (by eye) | presenter hair |

## Characters and props
- Presenter: a 2D cartoon, brown hair, green visor glasses, a plain red tee, drawn flat with a soft shadow. Hands and mouth are the only parts that move. About six holds (pointing up, hands together, hand to chin, both hands on the head, open palms).
- Props: a rack server (grey box with small port LEDs, a brand plate), a globe with lit lines, a stopwatch, a sheet of paper that shatters, a Docker whale icon, a crypto-coin logo, a web-page card, a certificate card. The skill draws its own versions with other shapes and colours; none of these are reused.

## 3D and illustration look
- Render style: soft, shaded 3D objects with flat black panels; matte plastic and brushed metal (estimated by eye); no hard outlines.
- Lighting: one key from the top left, a cool rim; no lens flare.
- Camera: a fixed frame; objects turn, slide and zoom in place (no camera moves across the whole stage except one 109 px slide).

## Music and sound (recorded for the record)
- No music bed in practice (stem active 1%). Earshot tags a funk / hip-hop flavour on 0-27 s at weak confidence; not used.
- Voice-led: a single narrator. Effects are short pops, clicks and ticks on the words, a few hard hits on the claims. See style.md (Sound map) for what it does; the skill can use its own sounds.
