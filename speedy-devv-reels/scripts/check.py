# check.py <run dir> : scores a finished run against checklist.md (62 items) and writes <run dir>/score.md + score.json.
# Run with a numpy python (any python with numpy and opencv). Each item is PASS / FAIL / EYE (needs a look) / NA.
# Score = PASS / (PASS + FAIL + EYE). An EYE item counts as not passed until someone looks and marks it in eye.json.
import json, os, re, subprocess, sys, glob
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.abspath(sys.argv[1])
F = json.load(open(os.path.join(HERE, '..', 'formula.json')))
SKILL = os.path.abspath(os.path.join(HERE, '..'))
REFS = os.environ.get('REFS', os.path.join(SKILL, 'refs'))   # your reference transcripts: refs/*.txt
p = lambda *a: os.path.join(RD, *a)
rd = lambda f: open(p(f)).read() if os.path.exists(p(f)) else ''
R = json.load(open(p('reel.json'))); M = json.load(open(p('manifest.json'))); WJ = json.load(open(p('words.json')))
HTML = rd('hf/index.html'); FPS = M['fps']; N = M['frames']; W = M['words']
EYE = json.load(open(p('eye.json'))) if os.path.exists(p('eye.json')) else {}
res = {}
def put(n, st, why): res[n] = (st, why)
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
script_txt = rd('script.txt'); sw = [norm(x) for x in script_txt.split() if norm(x)]

# ---------- facts ----------
rows = []
for ln in rd('facts.md').splitlines():
    c = [x.strip() for x in ln.strip().strip('|').split('|')]
    if ln.startswith('|') and len(c) >= 7 and c[0].isdigit(): rows.append(dict(zip(['n', 'fact', 'quote', 'url', 'type', 'read', 'summ'], c)))
nums = sorted({re.sub(r'[^\d.]', '', t).strip('.') for t in script_txt.split() if re.search(r'\d', t)})
facttxt = ' '.join(r['fact'] + ' ' + r['quote'] for r in rows).replace(',', '')
src_rows = [r for r in rows if r['type'].split()[0] in ('primary', 'secondary')]
miss_fields = [r['n'] for r in src_rows if not all(r[k] and r[k] != '—' for k in ('fact', 'quote', 'url', 'type', 'read', 'summ'))]
miss_nums = [n for n in nums if n not in facttxt]
put(1, 'PASS' if rows and not miss_fields and not miss_nums else 'FAIL',
    f'{len(rows)} facts; rows missing fields: {miss_fields or "none"}; script numbers not in facts: {miss_nums or "none"} (claims other than numbers: by eye)')
BAD = ('reddit.', 'quora.', 'twitter.', 'x.com', 'facebook.', 'instagram.', 'tiktok.', 'youtube.', 'wikipedia.', 'medium.com')
badsrc = [r['n'] for r in src_rows if any(b in r['url'] for b in BAD)]
untyped = [r['n'] for r in rows if r['type'].split()[0] not in ('primary', 'secondary', 'inference')]
put(2, 'PASS' if src_rows and not badsrc and not untyped else 'FAIL', f'never-a-source domains: {badsrc or "none"}; untyped rows: {untyped or "none"}')
weak = []
for n in nums:
    hit = [r for r in src_rows if n in (r['fact'] + r['quote']).replace(',', '')]
    if not any(r['type'].startswith('primary') for r in hit) and len({re.sub(r'https?://([^/]+).*', r'\1', r['url']) for r in hit}) < 2: weak.append(n)
put(3, 'PASS' if not weak else 'FAIL', f'numbers without a primary or two sources: {weak or "none"}')
sec = [r['n'] for r in src_rows if r['type'].startswith('secondary')]
put(4, 'PASS' if not sec else 'EYE', 'no secondary-only facts' if not sec else f'secondary facts {sec}: check the script does not say them as certain')
chg = [r for r in rows if re.search(r'price|\$|users?|version|record|followers|views', r['fact'], re.I)]
put(5, 'PASS' if all('re-check' in (r['fact'] + r['summ']).lower() for r in chg) else 'FAIL', f'{len(chg)} changeable facts' + ('' if not chg else ', all flagged re-check' if all('re-check' in (r['fact'] + r['summ']).lower() for r in chg) else ', some not flagged'))
put(6, 'PASS' if rd('cut.md').strip() else 'FAIL', 'cut.md present' if rd('cut.md').strip() else 'cut.md missing or empty')
longq = [q for q in [r['quote'] for r in rows] + re.findall(r'"([^"]+)"', rd('cut.md')) if len(q.strip('"').split()) >= 15]
put(7, 'PASS' if not longq else 'FAIL', f'quotes of 15+ words: {longq or "none"}')
hits = []
for f in sorted(glob.glob(os.path.join(REFS, '*.txt'))):
    tw = re.findall(r"[a-z0-9']+", open(f).read().lower()); grams = {tuple(tw[i:i + 6]) for i in range(len(tw) - 5)}
    s6 = re.findall(r"[a-z0-9']+", script_txt.lower())
    hits += [' '.join(s6[i:i + 6]) for i in range(len(s6) - 5) if tuple(s6[i:i + 6]) in grams]
put(8, 'PASS' if not hits else 'FAIL', f'6-word runs shared with your reference transcripts: {sorted(set(hits)) or "none"} ({len(glob.glob(os.path.join(REFS, "*.txt")))} transcripts read)')
op = rd('openings.md'); nop = len(re.findall(r'(?m)^\d\.\s', op))
put(9, 'PASS' if nop == 5 and re.search(r'(?im)^pick', op) else 'FAIL', f'{nop} openings, pick written: {bool(re.search(r"(?im)^pick", op))}')
de = rd('description.md')
put(10, 'PASS' if de and not re.search(r'(^|\s)#\w', de) else 'FAIL', 'description.md has no hashtags' if de else 'description.md missing')

# ---------- file, voice ----------
def probe(f, q): return subprocess.run(['ffprobe', '-v', 'error'] + q + [f], capture_output=True, text=True).stdout.strip()
mp4 = p('reel.mp4')
if os.path.exists(mp4) and os.path.getmtime(mp4) < os.path.getmtime(p('manifest.json')): sys.exit('reel.mp4 is older than manifest.json: render first (make.py)')
if os.path.exists(mp4):
    dur = float(probe(mp4, ['-show_entries', 'format=duration', '-of', 'csv=p=0']))
    v = probe(mp4, ['-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0'])
    a = probe(mp4, ['-select_streams', 'a:0', '-show_entries', 'stream=codec_name', '-of', 'csv=p=0'])
    ok = 30.0 <= dur <= 45.0 and v.startswith('1080,1920,30/1') and a == 'aac'
    put(11, 'PASS' if ok else 'FAIL', f'{dur:.2f} s, {v}, audio {a or "none"}')
else: dur = 0; put(11, 'FAIL', 'reel.mp4 missing')
spans = sorted((w['s'], w['e']) for w in W); tot, cs, ce = 0, *spans[0]
for s, e in spans[1:]:
    if s - ce < 0.35: ce = max(ce, e)
    else: tot += ce - cs; cs, ce = s, e
tot += ce - cs; share = tot / (dur or N / FPS) * 100
put(12, 'PASS' if 81 <= share <= 93 else 'FAIL', f'voice on {share:.0f}% of the clip (spans joined across gaps under 0.35 s)')
wpm = len(W) / (max(w['e'] for w in W) - W[0]['s']) * 60
put(13, 'PASS' if 175 <= wpm <= 225 else 'FAIL', f'{wpm:.0f} words a minute')
hw = [norm(w['word']) for w in WJ['words'] if norm(w['word'])]
put(14, 'PASS' if hw == sw else 'FAIL', 'Whisper words match the script' if hw == sw else f'differences: {len(set(enumerate(hw)) ^ set(enumerate(sw)))} positions')
vl = rd('voice.log')
put(15, 'PASS' if re.search(r'\b1 request\(s\)', vl) else ('FAIL' if vl else 'FAIL'), 'voice.log says 1 request' if re.search(r'\b1 request\(s\)', vl) else 'voice.log missing or more than one request')

# ---------- hook ----------
first = M['chunks'][0]['start']
put(16, 'PASS' if first <= 2 else 'FAIL', f'first caption word on at frame {first}')
put(17, 'PASS' if M['hook_end'] <= 2.0 else 'FAIL', f'opening line ends at {M["hook_end"]:.2f} s')

# ---------- pixels ----------
def frames_gray(w=180, h=320):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp4, '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)
def frame_rgb(n):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp4, '-vf', f'select=eq(n\\,{n})', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).astype(np.int16)
G = frames_gray() if dur else None
if G is not None:
    d = (np.abs(np.diff(G, axis=0)) > 12).mean(axis=(1, 2)) * 100
    firstchg = next((i + 1 for i in range(len(d)) if d[i] > 0.15), None)
    put(18, 'PASS' if firstchg is not None and firstchg <= 30 else 'FAIL', f'first visible change at frame {firstchg}')
    # pacing, check.py's method (his numbers in cross-reel 2026-12-11 come from it)
    a = G[:, :176]; dd = (np.abs(np.diff(a, axis=0)) > 12).mean(axis=(1, 2)) * 100
    thr = max(8.0, np.percentile(dd, 90)); bursts, i = [], 0
    while i < len(dd):
        if dd[i] > thr:
            j = i
            while j < len(dd) and dd[j] > thr * 0.5: j += 1
            bursts.append(i); i = j
        else: i += 1
    every = len(a) / FPS / max(1, len(bursts)); quiet = (dd < 2).mean() * 100
    mot = (np.abs(np.diff(G, axis=0)) > 6).mean() * 100
    put(46, 'PASS' if 1.3 <= every <= 3.5 else 'FAIL', f'{len(bursts)} bursts, one every {every:.2f} s (his 1.31-8.59, median 2.45; target 1.3-3.5)')
    put(47, 'PASS' if 18 <= quiet <= 72 else 'FAIL', f'quiet frames {quiet:.0f}% (target 18-72)')
    put(48, 'PASS' if 3.3 <= mot <= 16.4 else 'FAIL', f'motion above 6 levels {mot:.1f}% (target 3.3-16.4)')
    # caption ink: baselines, centring
    bl_err, cen_err, BL, CEN = [], [], [], []
    for ch in M['chunks']:
        f = ch['end'] - 1 if ch['end'] - 1 > ch['start'] + 2 else ch['start'] + 2
        img = frame_rgb(min(f, N - 1)); band = img[260:500, 40:1040]
        lum = band.mean(axis=2); sat = (band.max(2) - band.min(2)) / (band.max(2) + 1e-9)
        ink = (lum > 90) & (sat < 0.3)          # white and grey caption words; not the orange box, not dim stars
        ink &= np.convolve(ink.sum(0), np.ones(5), 'same')[None, :] >= 3
        rowsum = ink.sum(axis=1)
        if rowsum.max() == 0: continue
        nl = len(ch['lines']); IR = F['cap']['ink_ref']; exp = [383 - 4] if nl == 1 else [383, 461]; ref = [IR['one']] if nl == 1 else [IR['line1'], IR['line2']]
        for k, e in enumerate(exp):   # baseline = the sharpest fall in ink rows near the expected line (robust to y, p, g)
            lo, hi = e - 25 - 260, e + 14 - 260; seg = rowsum[max(0, lo):hi].astype(float)
            if seg.max() == 0: bl_err.append(99); continue
            dm = int(np.argmax(seg[:-1] - seg[1:]) + max(0, lo) + 261 - e) - ref[k]; bl_err.append(abs(dm)); BL.append((ch['lines'][k], dm))
        cols = np.where(ink.sum(axis=0) >= 6)[0]; cen_err.append(abs((cols.min() + cols.max()) / 2 + 40 - 540)); CEN.append((cen_err[-1], ' '.join(x for l in ch['lines'] for x in l) if isinstance(ch['lines'][0], list) else str(ch['lines'])))
    put(20, 'PASS' if bl_err and max(bl_err) <= 4 else 'FAIL', f'per line (measured - expected): {[(" ".join(l), d) for l, d in BL if abs(d) > 4]}; caption baselines off by at most {max(bl_err) if bl_err else "n/a"} px over {len(bl_err)} lines (±4 px against the same measure on his frames: line 1 +1, line 2 +5, one line +5)')
    put(23, 'PASS' if cen_err and max(cen_err) <= 12 else 'FAIL', f'caption ink centre off by at most {max(cen_err):.1f} px from x 540 (worst: {max(CEN)[1][:40] if CEN else ""})')
    # background + accent
    offhue, bgok, stars = [], [], []
    acc = np.array([0xff, 0x6a, 0x33]) / 255.
    def hue(rgb):
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; mx = rgb.max(-1); mn = rgb.min(-1); c = mx - mn + 1e-9
        h = np.where(mx == r, ((g - b) / c) % 6, np.where(mx == g, (b - r) / c + 2, (r - g) / c + 4)) * 60
        return h, c / (mx + 1e-9), mx
    ah = hue(acc[None, None, :])[0][0, 0]
    for n in np.linspace(5, N - 5, 8).astype(int):
        img = frame_rgb(n) / 255.
        h, s, mx = hue(img); sat = (s > 0.45) & (mx > 0.3)
        dh = np.minimum(np.abs(h - ah), 360 - np.abs(h - ah))
        offhue.append((sat & (dh > (25 if R.get('bg_video') else 14))).mean() * 100)   # 3D: real warm materials (copper, wood) sit 0-40 deg
        edge = np.concatenate([img[:, :60].reshape(-1, 3), img[:, -60:].reshape(-1, 3)])
        med = np.median(edge, axis=0) * 255
        bgok.append(bool(med.max() <= 0x30) if R.get('bg_video') else bool(med.max() <= 0x1c + 6 and med[1] >= med[0]))   # 3D: his warm dark studio
        em = edge.max(-1) * 255; stars.append(int((em > np.median(em) + 20).sum()))   # star-dot pixels in the edge strips
    if R.get('bg_video'): put(31, 'PASS' if all(bgok) else 'FAIL', f'3D: edge median dark (his studio) in {sum(bgok)}/8 frames')
    else: put(31, 'PASS' if all(bgok) and 3 <= np.mean(stars) <= 3000 else 'FAIL', f'edge median dark teal in {sum(bgok)}/8 frames; {np.mean(stars):.0f} star-dot pixels per frame in the edge strips (sparse dots, no grid)')
    put(32, 'PASS' if max(offhue) < 0.5 else 'FAIL', f'saturated pixels off the orange hue: at most {max(offhue):.2f}% of a frame (limit 0.5%)')
else:
    for n in (18, 20, 23, 31, 32, 46, 47, 48): put(n, 'FAIL', 'no render')

# ---------- captions (page and timeline) ----------
css = lambda sel: (re.search(re.escape(sel) + r'\{([^}]*)\}', HTML) or [None, ''])[1]
ln, wd, past, bx, hd, key = css('.ln'), css('.wd'), css('.wd.past'), css('.bx'), css('.hd'), css('.wd.key')
C = F['cap']
ok19 = all(x in ln for x in ('font-family:"Figtree"', 'font-size:71.5px', 'line-height:80px', 'letter-spacing:-0.5px')) and 'font-weight:800' in wd and 'scaleY(1.06)' in wd
put(19, 'PASS' if ok19 else 'FAIL', 'Figtree 800, 71.5 px, -0.5 px, scaleY 1.06, 80 px line' if ok19 else f'.ln {ln} .wd {wd}')
LEAD = F['cap']['lead_frames']   # f = start x 30 - LEAD (his measured: LEAD = -3, i.e. 3 frames after the word starts)
dev = [(w['w'], w['f'] - (w['sf'] - LEAD)) for w in W if w['s'] >= 0.17 and abs(w['f'] - (w['sf'] - LEAD)) > 1]
put(21, 'PASS' if not dev else 'FAIL', f'words more than 1 frame off "start x 30 {"+" if LEAD < 0 else "-"} {abs(LEAD)}": {dev or "none"} (his median, 217 fitted words)')
nf = HTML.count("opacity:0.35,filter:'blur(4px)'")
put(22, 'PASS' if nf == len(W) else 'FAIL', f'{nf} faint 4 px entry frames for {len(W)} words')
pastn = HTML.count("className:'wd past'"); exp_past = sum(1 for ch in M['chunks'] for j, i in enumerate(ch['words']) if not W[i]['key'] and j + 1 < len(ch['words']))
ok24 = 'font-weight:500' in past and '#71716f' in past and 'letter-spacing:0.1px' in past and pastn == exp_past
put(24, 'PASS' if ok24 else 'FAIL', f'grey past style ok: {"#71716f" in past}; {pastn} past switches for {exp_past} words')
FUNC = {'a', 'an', 'the', 'by', 'to', 'of', 'in', 'on', 'at', 'for', 'with', 'and', 'or', 'but', 'who', 'that', 'which', 'is', 'was', 'it', 'its', 'my', 'your', 'our', 'their', 'from', 'as', 'than', 'if', 'so'}
bad25, clause_n = [], 0
for ch in M['chunks']:
    n = len(ch['words']); last = W[ch['words'][-1]]; nxt = W[ch['words'][-1] + 1] if ch['words'][-1] + 1 < len(W) else None
    clause = re.search(r'[,.!?;:]$', last['w']) or nxt is None or nxt['s'] - last['e'] >= 0.3
    clause_n += bool(clause)
    if not (1 <= n <= 6) or (not clause and norm(last['w']) in FUNC): bad25.append(' '.join(x for l in ch['lines'] for x in l))
share25 = clause_n / len(M['chunks']) * 100
put(25, 'PASS' if not bad25 and share25 >= 70 else 'FAIL', f'{share25:.0f}% of chunks end at a clause end or pause (his 40 of 56 = 71%); chunks over 6 words or ending on a small word: {bad25 or "none"}')
multi26 = [' '.join(x for l in ch['lines'] for x in l) for ch in M['chunks'] if sum(W[i]['key'] for i in ch['words']) > 1]
boxed26 = sum(1 for ch in M['chunks'] if any(W[i]['key'] for i in ch['words'])) / len(M['chunks']) * 100
put(26, 'PASS' if not multi26 and 75 <= boxed26 <= 95 else 'FAIL', f'{boxed26:.0f}% of chunks have a boxed key word (his 47 of 56 = 84%; target 75-95%); chunks with two or more: {multi26 or "none"}')
ACC_R = R.get('accent', '#e8a06a'); ACCF_R = R.get('accent_fill', 'rgba(232,160,106,0.22)')   # a run may set its own accent (wireless-mouse: no orange, the person 2026-12-12)
ok27 = f'3.5px solid {ACC_R}' in bx and ACCF_R in bx and 'padding:0 12px' in key
put(27, 'PASS' if ok27 else 'FAIL', 'box 3.5 px #e8a06a, fill 0.22, 12 px padding' if ok27 else f'.bx {bx}')
ok28 = 'width:22px' in hd and '3px solid #fff' in hd and ACC_R in hd and '.hd.a' in HTML and '.hd.b' in HTML
put(28, 'PASS' if ok28 else 'FAIL', '22 px orange handles, 3 px white ring, top-left and bottom-right' if ok28 else hd)
bad29 = []
for ch in M['chunks']:
    for i in ch['words']:
        b = W[i]['box']
        if W[i]['key'] and (not b or not (W[i]['f'] < b[0] < b[1] <= ch['end'])): bad29.append(W[i]['w'])
put(29, 'PASS' if not bad29 else 'FAIL', f'boxes not inside "after the word, before the chunk ends": {bad29 or "none"}')
gaps = [M['chunks'][k + 1]['start'] - M['chunks'][k]['end'] for k in range(len(M['chunks']) - 1)]
put(30, 'PASS' if all(1 <= g <= 3 for g in gaps) else 'FAIL', f'blank frames between chunks: {sorted(set(gaps))}')

# ---------- look ----------
lab = css('.lab')
ok33 = 'JetBrains Mono' in lab and 'letter-spacing:3px' in lab and 'uppercase' in lab and re.search(r'font-size:22px', HTML) is not None
if R.get('bg_video'):   # 3D: his part labels are white bold caps, wide-tracked, on a leader line with a dot
    l3 = css('.l3t'); ok33 = 'font-weight:800' in l3 and 'letter-spacing:4px' in l3 and '.l3d' in HTML and all(lb['text'] == lb['text'].upper() for lb in R.get('labels', []))
    put(33, 'PASS' if ok33 else 'FAIL', '3D part labels: white bold caps, 4 px tracking, leader and dot' if ok33 else l3)
else: put(33, 'PASS' if ok33 else 'FAIL', 'mono caps labels, 3 px tracking, 22 px' if ok33 else lab)
put(34, 'EYE', 'glass panels and outlined cards: look at the contact sheet')
media = [f for f in glob.glob(p('hf', '**', '*'), recursive=True) if re.search(r'\.(png|jpe?g|webp|gif|mp4|mov|webm)$', f, re.I)]
if R.get('bg_video') and glob.glob(p('bg', '0000.png')):   # our own Blender render (bg/ frames -> hf/bg.mp4 by make.py) is drawn by code
    media = [f for f in media if os.path.basename(f) != R['bg_video']]
put(35, 'EYE' if not media else 'FAIL', f'media files in the build: {len(media)}; nothing of his on screen: by eye')
put(36, 'PASS' if not media and '<img' not in HTML and ('<video' not in HTML or R.get('bg_video')) else 'FAIL', 'all frames are HTML/SVG/CSS, no images or video' if not media else f'{media}')
pill_ok = F['pill']['y'] >= 60 and F['pill']['y'] + 50 <= 150 + 4
put(37, 'PASS' if pill_ok and bl_err and max(bl_err) <= 20 else 'FAIL', f'top label band y {F["pill"]["y"]}-{F["pill"]["y"] + 50} (his 60-150); caption baselines within {max(bl_err) if bl_err else "n/a"} px of 383/461; stage y {F["slots"]["main"]["y"]}-1800 inside his stage zone 170-1800 (his zones are by-eye bands except the captions)')

# ---------- proof pieces ----------
items = M['items']
numw = [w for w in W if re.search(r'\d', w['w'])]
bad38 = [w['w'] for w in numw if not any((it['kind'] in ('counter', 'big') or (it['kind'] == 'label3d' and re.search(r'\d', it.get('text', '')))) and abs(it['f'] - w['sf']) <= 3 for it in items)]
put(38, 'PASS' if not bad38 else 'FAIL', f'{len(numw)} spoken numbers; without a counter landing on the word: {bad38 or "none"}')
parts = R.get('parts')
if parts:
    def wf(word):
        for w in W:
            if norm(w['w']) == norm(word): return w['sf']
    bad39 = [pt for pt in parts if not any((it['kind'] in ('callout', 'step') or (it['kind'] == 'label3d' and norm(it.get('text', '')) == norm(pt))) and wf(pt) is not None and abs(it['f'] - wf(pt)) <= 3 for it in items)]
    put(39, 'PASS' if not bad39 else 'FAIL', f'{len(parts)} named parts; without a label on the word: {bad39 or "none"}')
else: put(39, 'NA' if R.get('parts') == [] else 'FAIL', 'reel.json has no "parts" list' if 'parts' not in R else 'no named parts in this script')
cnt = [it for it in items if it['kind'] == 'counter']
ok40 = True; why40 = []
for it in cnt:
    vals = [float(x.replace(',', '')) for x in re.findall(r"tl\.set\('#k\d+n',\{textContent:\"([\d.,]+)\"", HTML)]
    mono = all(b >= a for a, b in zip(vals, vals[1:])); eased = len(vals) > 4 and (vals[-1] - vals[int(len(vals) * 0.55)]) < 0.3 * (vals[-1] - vals[0] + 1e-9)
    ok40 &= mono and eased and vals[-1] == it['to']; why40.append(f'{len(vals)} roll steps, rising {mono}, eased end {eased}, lands on {vals[-1] if vals else None}')
ctr_css = css('.ctr'); ok40 &= '3px solid' in ctr_css
put(40, ('PASS' if ok40 else 'FAIL') if cnt else 'NA', '; '.join(why40) + ' (box 3 px; digits are one text run, not his separate slots)' if cnt else 'no counter')
sents = re.split(r'(?<=[.!?])\s+', script_txt.strip())
put(41, 'EYE', f'{len(R["scenes"])} scenes for {len(sents)} sentences, every word inside a scene; whether each piece fits its line: by eye')
trig = re.search(r'\b(source|sources|patent\w*|study|paper|docs|according)\b', script_txt, re.I)
has_src = any(it['kind'] == 'sources' for s in R['scenes'] for it in s['items']) or bool(re.search(r'(?i)source', R.get('source', {}).get('text', '')))
put(42, 'PASS' if (has_src or not trig) else 'FAIL', f'"where this comes from" beat: {bool(trig)}; source card: {has_src}')

# ---------- camera ----------
ct = R.get('camera_type')
put(43, 'PASS' if ct in ('cuts', 'travel') else 'FAIL', f'camera type: {ct}')
cam = F['camera']; en = F['enter']
ok44 = (cam['punch_scale'] == 1.04 and cam['pullback_ratio'] == 0.85 and cam['whip_px_range'][0] <= cam['whip_px'] <= cam['whip_px_range'][1]
        and cam['whip_frames_range'][0] <= cam['whip_frames'] <= cam['whip_frames_range'][1] and 6 <= cam['push_frames'] <= 25 and en['dy'] == 87 and en['frames'] == 9)
moves = {m['move'] for s in M['scenes'] for m in s['camera']}
put(44, 'PASS' if ok44 and moves <= {'punch', 'pullback'} else 'FAIL', f'push {cam["push_frames"]} frames, whip {cam["whip_px"]} px over {cam["whip_frames"]} frames, punch x{cam["punch_scale"]}, pull-back {cam["pullback_ratio"]}, card rise {en["dy"]} px over {en["frames"]} frames; moves used {sorted(moves)}')
sfs = [w['sf'] for w in W]
onw = lambda f: min(abs(f - x) for x in sfs) <= 3
bad45 = [s['id'] for s in M['scenes'][1:] if not onw(s['f'])] + [m['move'] for s in M['scenes'] for m in s['camera'] if not onw(m['f'])]
put(45, 'PASS' if not bad45 else 'FAIL', f'cuts/moves off a word start: {bad45 or "none"}')

# ---------- sound ----------
cues = M['sfx']
put(49, 'PASS' if all(onw(c['f']) for c in cues) else 'FAIL', f'{len(cues)} hits, all within 3 frames of a word: {all(onw(c["f"]) for c in cues)}')
gap_ok = all((b['f'] - a['f']) / FPS >= 2.0 for a, b in zip(cues, cues[1:]))
pre = [c for c in cues if c['f'] / FPS < M['hook_end']]
if R.get('sfx') == 'none': put(50, 'PASS' if not cues else 'FAIL', 'no effects, like the reference')
else: put(50, 'PASS' if gap_ok and not pre and all(c['kind'] in ('tick', 'pop', 'send', 'faint') for c in cues) else 'FAIL', f'gaps >= 2 s: {gap_ok}; under the hook line: {len(pre)}; kinds {sorted({c["kind"] for c in cues})}')
put(51, 'PASS' if not M.get('bed') else 'FAIL', 'no music bed')
if dur:
    lo = subprocess.run(['ffmpeg', '-nostats', '-i', mp4, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', lo)[-1]); TP = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', lo)[-1])
    g = F['sfx']['gain_db']
    put(52, 'PASS' if abs(I + 14) <= 1.0 and TP <= -1.0 and all(-36 <= v <= -6 for v in g.values()) else 'FAIL', f'{I:.1f} LUFS, true peak {TP:.1f} dBTP; effects set {min(g.values())} to {max(g.values())} dB under the voice')
else: put(52, 'FAIL', 'no render')

# ---------- CTA, delivery ----------
cf = M.get('cta_f')
NOEND = R.get('ending') == 'none'   # the reference reel ends with no card (De1g)
if NOEND: put(53, 'PASS' if cf is None else 'FAIL', 'ending: none, like the reference; no card drawn' if cf is None else 'ending is none but a cta card was drawn')
else: put(53, 'PASS' if cf is not None and (N - cf) / FPS >= 1.5 and M['scenes'][-1]['kinds'] == ['cta'] else 'FAIL', f'send card from {cf / FPS if cf else 0:.2f} s to the end ({(N - (cf or N)) / FPS:.2f} s on screen)')
last = sents[-1].lower(); card = next((it for s in R['scenes'] for it in s['items'] if it['kind'] == 'cta'), {})
if NOEND: put(54, 'PASS' if not re.search(r'\b(send|share)\b', last) else 'FAIL', 'no ask card and no send/share line, like the reference')
else: put(54, 'PASS' if card and re.search(r'\b(send|share)\b', last) and re.search(r'send|share', card.get('title', 'Send to').lower()) else 'FAIL', f'voice: "{sents[-1]}"; card: "{card.get("title", "Send to")}"')
put(55, 'PASS' if os.path.exists(mp4) else 'FAIL', 'reel.mp4 written; this score.md is the report' if os.path.exists(mp4) else 'no mp4')
rl = rd('run.log')
put(56, 'PASS' if re.search(r'(?m)^fresh session: yes', rl) and re.search(r'(?m)^hand fixes: 0', rl) else 'FAIL', 'run.log shows a fresh session with no hand fixes' if rl else 'no run.log (not a fresh one-shot run)')

# ---------- the real thing, broken down ----------
ob = R.get('object') or {}
LIC = open(os.path.join(SKILL, 'LICENSES.md')).read() if os.path.exists(os.path.join(SKILL, 'LICENSES.md')) else ''
mid = os.path.splitext(os.path.basename(ob.get('model', '')))[0]
credit_ok = ob.get('license', '').upper().startswith('CC0') or bool(re.search(r'(?i)cc[ -]?by', rd('credits.md')))
own57 = ob.get('model', '').startswith('own') and os.path.exists(p('mouse.py') if 'mouse' in ob.get('name', '') else p(ob.get('script', '')))   # our own model: nothing to credit
put(57, 'PASS' if R.get('bg_video') and (own57 or (mid and os.path.exists(ob.get('model', '')) and mid in LIC and credit_ok)) else 'FAIL',
    f'object: {ob.get("name", "none")}; model file {"found" if os.path.exists(ob.get("model", "")) else "missing"}; licence logged: {bool(mid) and mid in LIC}; credit: {credit_ok}')
labs = R.get('labels', []); lab_ok = []
wf = {}
for w_ in W: wf.setdefault(norm(w_['w']), []).append(w_['sf'])
def fr_of(ref, after=0):
    if isinstance(ref, int): return W[ref]['sf']
    hits = [f for f in wf.get(norm(ref), []) if f >= after]; return hits[0] if hits else None
last = 0; spans = []
for lb in labs:
    on = fr_of(lb['at'], last); off = fr_of(lb['until'], on or 0) if lb.get('until') else N
    if on is not None: last = on
    spans.append((lb, on, off))
long_ok = [(off - on) / FPS >= 0.6 for lb, on, off in spans if on is not None and off is not None]
tag = ' / '.join(t.get('text', '') for t in (R['tag'] if isinstance(R.get('tag'), list) else [R.get('tag') or {}]))   # one tag or one per shot
put(58, 'PASS' if len(spans) >= 3 and len(long_ok) == len(spans) and all(long_ok) and re.search(r'(?i)illustration', tag) else 'FAIL',
    f'{len(spans)} labels, shortest {min(((o2 - o1) / FPS for _, o1, o2 in spans if o1 is not None and o2 is not None), default=0):.2f} s; tag "{tag}"')
A3 = json.load(open(p(R.get('anchors', 'anchors.json')))) if R.get('bg_video') and os.path.exists(p(R.get('anchors', 'anchors.json'))) else {}
bad = []
for lb, on, off in spans:
    words_ok = lb['text'] == lb['text'].upper() and 1 <= len(lb['text'].split()) <= 2
    pts = A3.get(lb['part'], [])[on or 0:off or 0]; stem = lb.get('stem', F.get('label3d', {}).get('stem', 120))
    out = [i for i, (x, y) in enumerate(pts) if not (60 <= x <= 1020 and 560 <= y <= 1760 and y - stem - 40 >= 520)]
    if not words_ok or out or not pts: bad.append(f'{lb["text"]}: {len(out)} frames outside' if pts else f'{lb["text"]}: no anchor')
put(59, 'PASS' if spans and not bad else 'FAIL', '; '.join(bad) if bad else f'{len(spans)} labels in frame on every frame')
nbg = len(glob.glob(p('bg', '[0-9][0-9][0-9][0-9].png')))
lead = 'tpad=start=1' in open(os.path.join(HERE, 'make.py')).read()
put(60, 'PASS' if R.get('bg_video') and nbg >= N and lead else 'FAIL', f'{nbg} bg frames for {N} reel frames; one-frame lead in make.py: {lead}')
REFS = os.path.join(HERE, '..', '..', '..', 'refs')
refs = [os.path.join(REFS, r + '.mp4') for r in R.get('reference', ['De1g_WXsVJC', 'DeW3kuNM2v5', 'DecOLvTsuFH'])]
if os.path.exists(mp4) and all(os.path.exists(r) for r in refs):
    sys.path.insert(0, HERE); import busy
    ok62, o62, h62 = busy.judge(mp4, refs)
    put(62, 'PASS' if ok62 else 'FAIL', f'bright {o62[1]:.1f}% (limit {h62[1] * 1.25:.1f}%), edges {o62[0]:.2f}% (limit {h62[0] * 1.15:.2f}%) against {len(refs)} of his reels')
else: put(62, 'FAIL', 'no render or reference reels missing')
put(61, 'EYE', 'look at the contact sheet next to his frames, then mark 61 in eye.json')

# ---------- write ----------
for k, v in [(k, v) for k, v in EYE.items() if k.isdigit()]:
    if int(k) in res and res[int(k)][0] == 'EYE': res[int(k)] = (v, res[int(k)][1] + ' (marked by eye)')
order = sorted(res); cnts = {s: sum(1 for k in order if res[k][0] == s) for s in ('PASS', 'FAIL', 'EYE', 'NA')}
den = cnts['PASS'] + cnts['FAIL'] + cnts['EYE']; score = cnts['PASS'] / den * 100 if den else 0
names = {int(m.group(1)): m.group(2) for m in re.finditer(r'(?m)^(\d+)\. (.{0,70})', open(os.path.join(HERE, '..', 'checklist.md')).read())}
out = [f'# Score: {score:.1f}% ({cnts["PASS"]} of {den} pass; {cnts["FAIL"]} fail, {cnts["EYE"]} need a look, {cnts["NA"]} not applicable)', '',
       '| # | Item | Result | Detail |', '|---|---|---|---|']
out += [f'| {k} | {names.get(k, "").replace("|", "/")}… | {res[k][0]} | {res[k][1].replace("|", "/")} |' for k in order]
open(p('score.md'), 'w').write('\n'.join(out) + '\n')
json.dump({'score': score, 'counts': cnts, 'items': {k: res[k] for k in order}}, open(p('score.json'), 'w'), indent=1)
print(out[0]); [print(f'  {k:>2} {res[k][0]:4} {res[k][1][:150]}') for k in order if res[k][0] != 'PASS']
