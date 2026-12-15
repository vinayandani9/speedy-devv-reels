# busy.py <our mp4> <his mp4> [more of his] : how busy and bright the picture is, ours against his (12 frames each, under the captions).
# edges = share of pixels on a strong edge (lots of small parts, wires, food, text = busy); bright = share of pixels above 60% white.
# Pass: our edges <= his max x 1.15 and our bright share <= his max x 1.25. Run with a python that has numpy and opencv.
import subprocess, sys, numpy as np
def frames(path, n=12):
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    for t in np.linspace(0.5, d - 0.5, n):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', path, '-frames:v', '1', '-vf', 'scale=540:960,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
        yield np.frombuffer(raw, np.uint8).reshape(960, 540).astype(float)[280:880, 20:520]
def stats(path):
    e, b = [], []
    for f in frames(path):
        gx = np.abs(np.diff(f, axis=1))[:-1]; gy = np.abs(np.diff(f, axis=0))[:, :-1]
        e.append(float(((gx + gy) > 40).mean() * 100)); b.append(float((f > 153).mean() * 100))
    return float(np.median(e)), float(np.median(b))
def judge(ours_path, his_paths):
    ours = stats(ours_path); his = [stats(p) for p in his_paths]
    me, mb = max(h[0] for h in his), max(h[1] for h in his)
    return ours[0] <= me * 1.15 and ours[1] <= mb * 1.25, ours, (me, mb)
if __name__ == '__main__':
  ours = stats(sys.argv[1]); his = [stats(p) for p in sys.argv[2:]]
  me, mb = max(h[0] for h in his), max(h[1] for h in his)
  for p, h in zip(sys.argv[2:], his): print(f'his {p.split("/")[-1]}: edges {h[0]:.2f}%, bright {h[1]:.1f}%')
  ok = ours[0] <= me * 1.15 and ours[1] <= mb * 1.25
  print(f'ours: edges {ours[0]:.2f}%, bright {ours[1]:.1f}% -> {"PASS" if ok else "FAIL"} (limits: edges {me * 1.15:.2f}%, bright {mb * 1.25:.1f}%)')
