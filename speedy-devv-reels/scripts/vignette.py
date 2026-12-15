# vignette.py <run dir> [angle] : his dark frame edges (checklist item 31: the median of the left and right 60 px stays at or under 0x30),
# added to the rendered 3D frames after whip.py. Measured on the wireless-mouse render (2026-12-12): our lit desk left the edges at
# 33-113; ffmpeg's vignette at PI/3.2 brought them to 16-38 and kept the brightest parts (p95) inside his 122-200.
# Each frame is done once: done frames are listed in bg/.vignetted, so a second run never darkens them twice.
import json, os, subprocess, sys
RD = os.path.abspath(sys.argv[1]); BG = os.path.join(RD, 'bg'); ANG = sys.argv[2] if len(sys.argv) > 2 else 'PI/3.2'
mark = os.path.join(BG, '.vignetted'); done = set(json.load(open(mark))) if os.path.exists(mark) else set()
todo = sorted(f for f in os.listdir(BG) if f.endswith('.png') and f not in done)
for k, f in enumerate(todo):
    p = os.path.join(BG, f); tmp = p + '.tmp.png'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-vf', f'vignette=angle={ANG}', tmp], check=True); os.replace(tmp, p)
    done.add(f)
    if k % 100 == 0: json.dump(sorted(done), open(mark, 'w'))
json.dump(sorted(done), open(mark, 'w'))
print(f'vignette {ANG}: {len(todo)} frames')
