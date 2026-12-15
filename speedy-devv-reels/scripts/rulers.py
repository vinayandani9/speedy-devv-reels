# scene.py his.jpg out_cmp.jpg y0 y1 layer1.png [layer2.png ...] : stack our layers (first is bottom) over black,
# MASK=mask.png leaves the white pixels out of both scores (caption/tag ink, agreed 2026-12-14). Score the ruler (+-2 px, 24 levels) and the dark-strict check on rows y0..y1, list where misses gather, write his|ours|diff.
import sys, cv2, numpy as np, collections
his = cv2.imread(sys.argv[1]).astype(float); y0, y1 = int(sys.argv[3]), int(sys.argv[4])
acc = np.zeros_like(his)
for p in sys.argv[5:]:
    o = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(float); a = o[..., 3:4] / 255; acc = o[..., :3] * a + acc * (1 - a)
L = lambda c: c[..., 2] * .299 + c[..., 1] * .587 + c[..., 0] * .114
hl, ol = L(his), L(acc)
best = np.full(hl.shape, 999.)
for dy in range(-2, 3):
    for dx in range(-2, 3): best = np.minimum(best, np.abs(hl - np.roll(np.roll(ol, dy, 0), dx, 1)))
m = np.zeros(hl.shape, bool); m[y0:y1] = True
import os
if os.environ.get('MASK'): m &= cv2.imread(os.environ['MASK'], 0) < 128  # caption/tag ink left out (tools/capmask.py)
ok = best < 24; oks = np.where(hl < 60, best < 8, best < 24)
print(f"ruler {100 * ok[m].mean():.2f}%  dark-strict {100 * oks[m].mean():.2f}%  pixels {m.sum()}  mean abs {np.abs(acc - his)[m].mean():.1f}")
ys, xs = np.where(m & ~ok); c = collections.Counter([(y // 20 * 20, x // 60 * 60) for y, x in zip(ys, xs)])
print('miss clusters (y,x):', sorted(c.items(), key=lambda t: -t[1])[:12])
d = np.clip(128 + 2 * (ol - hl), 0, 255).astype(np.uint8); d = cv2.cvtColor(d, cv2.COLOR_GRAY2BGR)
s = .5; cut = lambda im: cv2.resize(im[y0:y1].astype(np.uint8), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
cv2.imwrite(sys.argv[2], np.hstack([cut(his), cut(acc), cut(d)]))
