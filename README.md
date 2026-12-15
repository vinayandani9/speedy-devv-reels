# speedy-devv-reels

A free Claude Code skill and style guide for dark 3D explainer reels, studied from the public reels of @speedy_devv.

> Not his product. He did not make or endorse it. It contains none of his footage, frames, audio, art or words: only our measurements of how his reels are built.

## What is inside
- `speedy-devv-reels/`: the skill. Give it one topic line and it makes a 30-45 s, 1080x1920 explainer reel.
- `speedy-devv-reels/STYLE-GUIDE.md`: what 17 of his reels share, counted and measured.
- `speedy-devv-reels/style-guides/<reel>/`: one breakdown per reel: camera moves, kinetic moves and their timing, transitions, captions, pacing, sound map, look.

## The method, as one-shot prompts
Paste each one into Claude Code, in order. Works for any creator.

### 1. Download their reels
```
Install yt-dlp if it is missing (brew install yt-dlp). Then download these public Instagram reels into a folder called refs/, one mp4 per reel, named by the reel id. Tell me which ones failed. Links:
<paste 10-20 reel links from one creator>
```

### 2. Keep them in one folder
```
Check refs/. List every reel with its length, size and resolution, and move anything that is not a vertical video into refs/skipped/. Then make one subfolder per reel (refs/<id>/) and move each mp4 into its own subfolder.
```

### 3. Let Claude study every reel
```
Study every reel in refs/, one at a time, frame by frame. Use ffmpeg to pull frames and a Whisper model for word timings. For each reel, write refs/<id>/style.md with numbers, not opinions: the hook in the first 3 seconds; every cut and camera move (time, type, how many frames); the captions (position, size, words per chunk, which word is highlighted); labels, counters and cards on screen; the pacing (how often something new appears, how long anything stays still); and the sound (voice level, music bed or none, each effect and the word it lands on). Mark anything you estimated. Do not copy any of their words into the file.
```

### 4. Write one style guide across all of them
```
Read every refs/*/style.md and write STYLE-GUIDE.md. For each habit, count how many reels do it. What most reels share is the style; what only one reel does goes under "options", so no single reel misleads you. Give measured ranges for length, words a minute, cuts, camera moves, captions and sound. Use my colours and my font, not theirs: <your colours and font>.
```

### 5. Turn the guide into a skill
```
Turn STYLE-GUIDE.md into a Claude Code skill at ~/.claude/skills/my-reel-style/SKILL.md. Given one topic, it should: find facts with a source for each, write a 30-45 second script in my own words, make the voice-over, build the scenes to the numbers in the guide, render a 1080x1920 mp4, and check the result against the guide before handing it to me.
```

## Or use ours
```
mkdir -p ~/.claude/skills
cp -r speedy-devv-reels ~/.claude/skills/
claude
```
Then:
```
Use the speedy-devv-reels skill: make a reel about how a wireless mouse works.
```

**Needs:** Claude Code, Blender, ffmpeg, Python 3 with numpy and opencv, the HyperFrames CLI, a Deepgram key in `~/.config/deepgram/key` for the voice, and a local Whisper server with the OpenAI-style API (`WHISPER_URL`, default `http://127.0.0.1:3900`) for word timings.

## Credit
The style is studied from the public reels of [@speedy_devv](https://www.instagram.com/speedy_devv/). The skill, the measurements and the code are free under the MIT licence.
