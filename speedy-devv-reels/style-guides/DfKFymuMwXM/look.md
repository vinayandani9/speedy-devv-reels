# Look: speedy_devv, reel DfKFymuMwXM
Sampled 2026-12-11 from reel.mp4 (raw rgb24 frames via ffmpeg, full-resolution pixel probes at 1080x1920). Values are exact at the probed pixel; palette shares are from 108x192 frames, binned to 16 levels, so they are rounded.

## Background
- App screen (chat, Code tab): flat near-black warm grey #1a1a16 (corners and the header area, every frame). No gradient, no grid, no texture seen.
- Clip stage: near-black #0c0c0c to #0d0d0d (the frame around the clip is the app's dark card). Most clip frames are 35 to 42 percent #181818-#080808 pixels, i.e. the clip's own ground is nearly black.
- Clips carry their own colour: clip A has an orange glow centre (#7f2e14 at 11.5 s, #993516 at 4.5 s); clip B has a cool blue centre (#222f45 at 8.5 s); clip C a deep navy/brown centre (#130c00, #131e25 at 11.5 and 12.5 s).
- Vignette: the clip edges fall to the app's near-black; the glow sits in the centre of each clip. No grain seen.

## Type
- App UI and the phone keyboard: a neutral grotesque, closest free match Inter (regular 400 for body, 500 for the tab labels), white on dark grey.
- Caption chunks (on the clips): a bold grotesque (closest free match Inter 700), white #fcfcfa; the earlier words of a chunk are dimmed to about 55 percent grey; the current word is bold white. Size about 62 px at 1080x1920 (cap height about 45 px at y about 530). No box, no outline.
- Pill title, line 1: Inter 700, about 52 px, white. Line 2: an italic serif (closest free match Instrument Serif Italic), about 48 px, light grey.
- View counter: Inter 700 with tabular digits, about 60 px, white; the word "…" in regular 400, grey, about 42 px.
- End card: the word "…" in Inter 700, about 96 px, white (cap height about 70 px at y about 410 to 480). The keyword in quotes in a heavy grotesque (closest free match Inter 900), orange #d6734f, about 190 px (cap height about 140 px, y about 520 to 660), curly quotes in the same orange. "…" in Inter 700, about 90 px, white (y about 700 to 780). Letter spacing on the keyword: tight, about -2 percent.
- Case: sentence case for captions and CTA; the keyword in capitals; no all-caps labels other than the keyword.

## Palette (hex, sampled)
- App background #1a1a16; deep card #0c0c0c / #0d0d0d; pill fill #161b1e; status and composer grey #2a2a26 (estimated from frames).
- Keyword orange #d6734f (sampled at the quote, 300,600 on the CTA card at 15.5 s).
- Text white #fcfcfa; secondary grey about #9a9a94 (estimated from the pill's "…" word).
- Clip A glow #7f2e14 and #993516 (orange-brown); clip B #222f45 (navy); clip C #130c00 and #131e25.
- Rounded app card edges: about 48 px radius (estimated).

## 3D and illustration look (the clips)
- Render style: stylised low-poly 3D with soft emissive glow; the battery clip is made of chunky cracked shards with bevelled edges (flat-shaded tiles, cream and rust colour), small sparks as particles.
- Lighting: one warm key light from above, emissive orange cores; deep black surroundings; no shadows on the ground plane.
- Materials: matte plastic (laptop lid), glowing cells, glass sheets (touchscreen clip).
- Camera: slow orbit and a steady top-down-ish angle; a whip slide on clip C; no handheld shake.

## On-screen character
None in this reel. The end card's thumbnails show an older reel's cartoon host (red shirt, visor), which is not his character in this reel and is not reproduced here.

## Music and sound 
- A music bed under the voice, about -13 dB, machine-estimated tempo [label] (measure) or [label] (earshot: trap beat, vocal chop). Not confirmed by ear.
- A monologue voice, not a host. Effects: five short hits (ding, whoosh, thump) kept by sfx_profile.
