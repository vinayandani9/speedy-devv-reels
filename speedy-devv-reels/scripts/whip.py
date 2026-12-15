# whip.py <run dir> : his whip between shots (guide: 24-68 px over 3-14 frames), added to the rendered 3D frames after the render.
# The 3 frames before each cut in whips.json slide out to the left with a sideways blur; the 3 frames after it slide in from the right.
# Originals are kept in bg_nowhip/ the first time, so running it twice never doubles the whip.
import json, os, shutil, subprocess, sys
RD = os.path.abspath(sys.argv[1]); BG = os.path.join(RD, 'bg'); KEEP = os.path.join(RD, 'bg_nowhip')
W = json.load(open(os.path.join(RD, 'whips.json')))['whips']
os.makedirs(KEEP, exist_ok=True)
STEPS = [(-3, -24, 6), (-2, -44, 12), (-1, -68, 18), (0, 68, 18), (1, 44, 12), (2, 24, 6)]   # (frame offset, shift px, blur width px)
n = 0
for w in W:
    for off, dx, bl in STEPS:
        f = w + off; name = f'{f:04d}.png'; src = os.path.join(BG, name); keep = os.path.join(KEEP, name)
        if not os.path.exists(src): continue
        if not os.path.exists(keep): shutil.copy2(src, keep)
        d = abs(dx)
        tr = f'crop={1080 - d}:1920:{d}:0,pad=1080:1920:0:0:color=0x0d0d0d' if dx < 0 else f'crop={1080 - d}:1920:0:0,pad=1080:1920:{d}:0:color=0x0d0d0d'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', keep, '-vf', f'{tr},avgblur=sizeX={bl}:sizeY=1', src], check=True); n += 1
print(f'whips: {len(W)} cuts, {n} frames blurred and slid')
