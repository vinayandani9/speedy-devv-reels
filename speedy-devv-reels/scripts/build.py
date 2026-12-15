# build.py <reel dir> : reel.json + words.json (+ formula.json) -> hf/index.html, manifest.json, sfx.json
# Every frame is drawn here in HTML/SVG/CSS. Timing comes only from the voice's word times.
# Our recreation of a style studied from @speedy_devv's public videos; not his product, ships none of his files.
import json, os, re, sys, difflib, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(HERE, '..', 'formula.json')))
RD = os.path.abspath(sys.argv[1])
R = json.load(open(os.path.join(RD, 'reel.json')))
WJ = json.load(open(os.path.join(RD, 'words.json')))
PACE = R.get('pace', {})   # set by tune.py: loop_speed scales every loop, drift sets the per-scene camera drift
FPS = F['fps']; C = F['cap']; ACC = F['accent']; ACCF = F['accent_fill']; WHITE = F['white']
# a run may set its own accent in reel.json
ACC = R.get('accent', ACC); ACCF = R.get('accent_fill', ACCF)

# ---------- 1. script tokens, aligned in order to Whisper words ----------
raw = R['script'].split()
toks = []; FORCE = set()   # a lone "|" in the script forces a caption chunk break before the next word
for t in raw:
    if t == '|': FORCE.add(len(toks)); continue
    key = t.startswith('*') and t.rstrip('.,!?;:').endswith('*')
    toks.append({'w': t.replace('*', '').lstrip('~'), 'key': key, 'nobox': t.startswith('~')})
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
ww = WJ['words']
sm = difflib.SequenceMatcher(None, [norm(t['w']) for t in toks], [norm(w['word']) for w in ww], autojunk=False)
mp = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): mp[a + k] = b + k
for i, t in enumerate(toks):
    if i in mp: t['s'], t['e'] = ww[mp[i]]['start'], ww[mp[i]]['end']
# interpolate the few Whisper missed (in-order, never by nearest time)
for i, t in enumerate(toks):
    if 's' in t: continue
    p = next((j for j in range(i - 1, -1, -1) if 's' in toks[j]), None); q = next((j for j in range(i + 1, len(toks)) if 's' in toks[j]), None)
    a = toks[p]['e'] if p is not None else 0.0; b = toks[q]['s'] if q is not None else a + 0.3
    span = (q if q is not None else len(toks)) - (p if p is not None else -1)
    k = i - (p if p is not None else -1)
    t['s'] = round(a + (b - a) * (k - 0.5) / span, 3); t['e'] = round(t['s'] + 0.12, 3); t['interp'] = True
for i, t in enumerate(toks):   # outlier guard: a start after its own end or far after the next word's start is a Whisper glitch
    nx = toks[i + 1]['s'] if i + 1 < len(toks) else None
    if t['s'] > t['e'] or (nx is not None and t['s'] > nx + 0.5):
        pe = toks[i - 1]['e'] if i else 0.0
        t['s'] = round(max(pe, min(t['e'], nx if nx is not None else t['e']) - 0.25), 3); t['fixed'] = True
for i in range(1, len(toks)):  # order rule (after the guard, so one bad time can't push every later word)
    if toks[i]['s'] < toks[i - 1]['s']: toks[i]['s'] = toks[i - 1]['s']
fr = lambda s: int(round(s * FPS))
for t in toks: t['sf'] = fr(t['s'])

CUR = [0]   # words are looked up forward from the current scene's first word, so "A" never matches an earlier "a"
def word_at(ref, after=None):
    """'at' may be a token index or a word ('torn', 'torn#2' = 2nd from the scene start); returns token index."""
    if isinstance(ref, int): return ref
    w, _, n = str(ref).partition('#'); n = int(n or 1); c = 0
    st = CUR[0] if after is None else after
    exact = lambda x: re.sub(r'[^A-Za-z0-9]', '', x)
    for same in (lambda a, b: exact(a) == exact(b), lambda a, b: norm(a) == norm(b)):  # case-exact first ("A" vs "a")
        c = 0
        for i in range(st, len(toks)):
            if same(toks[i]['w'], w):
                c += 1
                if c == n: return i
    raise SystemExit(f'word "{ref}" not found in the script after word {st} ("{toks[st]["w"]}")')
at_f = lambda ref: toks[word_at(ref)]['sf']

# ---------- 2. caption chunks (1-6 words, break at clause ends and pauses) ----------
FUNC = {'a', 'an', 'the', 'by', 'to', 'of', 'in', 'on', 'at', 'for', 'with', 'and', 'or', 'but', 'who', 'that', 'which', 'is',
        'was', 'it', 'its', 'my', 'your', 'our', 'their', 'from', 'as', 'than', 'if', 'so'}
clauses, cur = [], []
for i, t in enumerate(toks):           # clause = up to punctuation or a pause of 0.3 s
    cur.append(i); nxt = toks[i + 1] if i + 1 < len(toks) else None
    if nxt is None or (i + 1) in FORCE or (not FORCE and (re.search(r'[,.!?;:]$', t['w']) or nxt['s'] - t['e'] >= C['pause_break'])):
        clauses.append(cur); cur = []
def fits(ch): return len(ch) <= C['max_words'] and len(' '.join(toks[j]['w'] for j in ch)) <= 2 * C['line_chars']
def split(cl):                          # his long clauses break after a content word, never after "a", "by", "who"
    if fits(cl): return [cl]
    best = None
    for k in range(1, len(cl)):
        if norm(toks[cl[k - 1]]['w']) in FUNC: continue
        L, Rr = cl[:k], cl[k:]
        cost = abs(len(L) - len(Rr)) + (0 if fits(L) else 50) + (0 if fits(Rr) else 50)
        if best is None or cost < best[0]: best = (cost, k)
    k = best[1] if best else len(cl) // 2
    return split(cl[:k]) + split(cl[k:])
chunks = [c for cl in clauses for c in (split(cl) if not FORCE else [cl])]
NUMRE = re.compile(r'\d')
for ch in chunks:
    ks = [i for i in ch if toks[i]['key']]
    for i in ks[1:]: toks[i]['key'] = False
    if not ks and len(ch) >= 3 and not any(toks[i].get('nobox') for i in ch):  # box one word per chunk of 3+ words (a number first, else the longest); a ~word marks a linking chunk with no box (9 of his 56 have none)
        nums = [i for i in ch if NUMRE.search(toks[i]['w'])]
        pick = nums[0] if nums else max(ch, key=lambda i: len(norm(toks[i]['w'])))
        toks[pick]['key'] = True

def split_lines(ch):
    txt = [toks[i]['w'] for i in ch]
    if len(' '.join(txt)) <= C['line_chars']: return [ch]
    best = min(range(1, len(ch)), key=lambda k: abs(len(' '.join(txt[:k])) - len(' '.join(txt[k:]))))
    return [ch[:best], ch[best:]]

for t in toks: t['f'] = t['sf'] - C['lead_frames']       # word appears 4 frames before it is spoken
for i in range(1, len(toks)): toks[i]['f'] = max(toks[i]['f'], toks[i - 1]['f'] + 1)
toks[0]['f'] = max(toks[0]['f'], 1)                        # first faint frame is frame 0
CH = []
for c, ch in enumerate(chunks):
    start = toks[ch[0]]['f'] - 1                           # faint frame of the first word
    CH.append({'words': ch, 'lines': split_lines(ch), 'start': start})
for c, chk in enumerate(CH):
    chk['end'] = (CH[c + 1]['start'] - C['blank_frames']) if c + 1 < len(CH) else None  # set later for the last chunk

# ---------- 3. scenes and timing ----------
scenes = R['scenes']
for s in scenes:
    if s is scenes[0]: s['_i'] = 0
    else: s['_i'] = word_at(s['at']); CUR[0] = s['_i']
    s['_f'] = toks[s['_i']]['sf']
CUR[0] = 0
MIN_SCENE = 2 * F['camera']['push_frames']   # a station must hold after the camera arrives (push 12 frames + 12 frames still)
for a, b in zip(scenes, scenes[1:]):
    if b['_f'] - a['_f'] < MIN_SCENE:
        sys.exit(f'scene starting at "{b["at"]}" comes only {b["_f"] - a["_f"]} frames after the one before (need {MIN_SCENE}+): merge the two scenes or start the later one on a later word')
voice_end = max(t['e'] for t in toks)
cta_f = next((toks[word_at(it.get('at', s['at']), s['_i'])]['sf'] for s in scenes for it in s['items'] if it['kind'] == 'cta'), None)
dur_s = voice_end + R.get('tail_s', F['tail_s'])   # a run may hold the last shot longer (his voice fills 81-93% of a reel)
if cta_f is not None: dur_s = max(dur_s, cta_f / FPS + F['cta']['hold_min'] + 0.15)
N = int(round(dur_s * FPS))
CH[-1]['end'] = N
for c, chk in enumerate(CH):
    # key box: on 8 frames after its word, 11 long, inside the chunk
    for i in chk['words']:
        if not toks[i]['key']: continue
        on = toks[i]['f'] + C['box_on_after']; off = min(on + C['box_len'], chk['end'])
        if off - on < C['box_min']: on = max(toks[i]['f'] + 1, chk['end'] - C['box_min'] - 3); off = min(on + C['box_len'], chk['end'])
        toks[i]['box'] = [on, off]
for s_i, s in enumerate(scenes): s['_end'] = scenes[s_i + 1]['_f'] if s_i + 1 < len(scenes) else N

# ---------- 4. drawing ----------
js, body = [], []
T = lambda f: f'{max(f, 0) / FPS - 0.0005:.4f}' if f > 0 else '0'
def tset(sel, props, f): js.append(f"tl.set({json.dumps(sel)},{props},{T(f)});")
def tto(sel, frm, to, f, frames, ease='power3.out'):
    js.append(f"tl.fromTo({json.dumps(sel)},{frm},{{...{to},duration:{frames / FPS:.4f},ease:'{ease}'}},{f / FPS:.4f});")
items_log, sfx_cands, uid = [], [], [0]
def nid(p): uid[0] += 1; return f'{p}{uid[0]}'
def enter(sel, f):
    e = F['enter']; tto(sel, '{opacity:0,y:%d}' % e['dy'], '{opacity:1,y:0}', f, e['frames'])

M = F['slots']['main']; LOW = F['slots']['lower']['y']
LAB = F['label']
def lab(text, x, y, color=None, weight=None, anchor='start', size=None):
    tr = {'start': '', 'middle': 'transform:translateX(-50%);', 'end': 'transform:translateX(-100%);'}[anchor]
    return (f'<div class="lab" style="left:{x}px;top:{y}px;{tr}color:{color or F["label_grey"]};'
            f'font-weight:{weight or LAB["weight"]};font-size:{size or LAB["size"]}px">{H.escape(text)}</div>')

def draw_panel(it, sid, has_lower):
    pid = nid('p'); x, y, w = M['x'], M['y'], M['w']; h = M['h'] if has_lower else M['h'] + 200
    vb = it.get('viewbox', f'0 0 720 {h - 200}')
    vw, vh = [float(v) for v in vb.split()[2:]]
    h = min(h, max(520, round((w - 60) * vh / vw) + 190))   # the panel fits its drawing: no empty half-panel
    if not has_lower: y = round(F['slots']['centre_y'] - h / 2)   # alone on the stage: centred
    ax, ay, aw, ah = x + 30, y + 90, w - 60, h - 190
    sc = min(aw / vw, ah / vh); ox = ax + (aw - vw * sc) / 2; oy = ay + (ah - vh * sc) / 2
    out = [f'<div class="item" id="{pid}"><div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'
           f'<div class="streak" style="left:{x + (w - F["panel"]["streak_w"]) / 2}px;top:{y + 1}px;width:{F["panel"]["streak_w"]}px"></div>']
    if it.get('label'): out.append(lab(it['label'], x + 42, y + 40))
    if it.get('tag'): out.append(lab(f"[ {it['tag']} ]", x + w - 42, y + 40, ACC, 700, 'end'))
    # every id inside a drawing gets the panel's prefix, so a topic's ids never clash with captions or other panels
    svg = re.sub(r'id="([^"]+)"', lambda m: f'id="{pid}_{m.group(1)}"', it['svg'])
    svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pid}_{m.group(1)})', svg)
    svg = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pid}_{m.group(1)}"', svg)
    out.append(f'<svg class="art" style="left:{ox:.1f}px;top:{oy:.1f}px;width:{vw * sc:.1f}px;height:{vh * sc:.1f}px" viewBox="{vb}">{svg}</svg>')
    if it.get('foot_left'): out.append(lab(it['foot_left'], x + 42, y + h - 58))
    if it.get('foot_right'): out.append(f'<div id="{pid}fr">' + lab(it['foot_right'], x + w - 42, y + h - 58, WHITE, 700, 'end') + '</div>')
    f0 = at_f(it.get('at', 0)) if it.get('at') is not None else None
    for st in it.get('steps', []):
        sf = at_f(st['at']); sel = re.sub(r'#([\w-]+)', lambda m: f'#{pid}_{m.group(1)}', st.get('show') or st.get('draw') or st.get('hide') or st.get('loop'))
        if st.get('show'): tset(sel, '{opacity:0}', 0); tto(sel, '{opacity:0}', '{opacity:1}', sf, 3, 'power2.out')
        if st.get('draw'):
            tset(sel, '{strokeDasharray:2000,strokeDashoffset:2000}', 0)
            js.append(f"tl.to({json.dumps(sel)},{{strokeDashoffset:0,duration:{st.get('frames', 10) / FPS:.4f},ease:'power2.inOut'}},{sf / FPS:.4f});")
        if st.get('hide'): tto(sel, '{opacity:1}', '{opacity:0.15}', sf, 3, 'power2.out')
        if st.get('loop'):   # a looping move inside the drawing (a wave scrolling, a dot travelling): {"loop": "#id", "x": -160, "y": 0, "period": 1.2}
            per = st.get('period', 1.2) / PACE.get('loop_speed', 1.0); reps = int(40 * PACE.get('loop_speed', 1.0)) + 40
            if st.get('yoyo'):   # a drift back and forth (a cloud breathing, a needle swinging), eased at both ends
                js.append(f"tl.fromTo({json.dumps(sel)},{{x:0,y:0}},{{x:{st.get('x', 0)},y:{st.get('y', 0)},duration:{per / 2:.4f},ease:'sine.inOut',repeat:{reps * 2 + 1},yoyo:true}},{sf / FPS:.4f});")
            else:                # a scroll that restarts each period (a wave or a stream drawn twice, one period apart)
                js.append(f"tl.fromTo({json.dumps(sel)},{{x:0,y:0}},{{x:{st.get('x', 0)},y:{st.get('y', 0)},duration:{per:.4f},ease:'none',repeat:{reps}}},{sf / FPS:.4f});")
        items_log.append({'kind': 'step', 'f': sf, 'word': st['at']})
    for co in it.get('callouts', []):
        cid = nid('c'); cf = at_f(co['at']); px, py = ox + co['x'] * sc, oy + co['y'] * sc
        side = co.get('side', 'right'); L = co.get('len', 34)
        x2 = px + L if side == 'right' else px - L
        out.append(f'<div class="co" id="{cid}"><svg class="full"><line x1="{px:.0f}" y1="{py:.0f}" x2="{x2:.0f}" y2="{py:.0f}" stroke="{ACC}" stroke-width="2.5"/>'
                   f'<circle cx="{px:.0f}" cy="{py:.0f}" r="7" fill="{ACC}" stroke="#fff" stroke-width="2.5"/></svg>'
                   + lab(co['text'], x2 + (8 if side == 'right' else -8), py - 15, ACC if co.get('hot', True) else F['label_grey'], 700, 'start' if side == 'right' else 'end') + '</div>')
        tset(f'#{cid}', '{opacity:0}', 0); tto(f'#{cid}', '{opacity:0,x:%d}' % (-10 if side == 'right' else 10), '{opacity:1,x:0}', cf, 4)
        items_log.append({'kind': 'callout', 'f': cf, 'word': co['at'], 'text': co['text']}); sfx_cands.append((cf, 'pop', 1))
    return ''.join(out) + '</div>', pid

def draw_counter(it, sid, centre):
    cid = nid('k'); K = F['counter']; y = (F['slots']['centre_y'] - K['h'] / 2) if centre else LOW
    y = it.get('y', y)   # a 3D reel can set its own height, so the number sits under the object
    x = (1080 - K['w']) / 2
    if it.get('near'):   # the number sits on the part it counts (his readouts live in the 3D picture): just under its anchor at the landing frame
        try:
            A_ = json.load(open(os.path.join(RD, R.get('anchors', 'anchors.json'))))[it['near']]
            ax_, ay_ = A_[min(len(A_) - 1, at_f(it['land']))]
            x = min(1080 - K['w'] - 40, max(40, ax_ - K['w'] / 2)); y = min(1480 - K['h'], max(560, ay_ + 230))   # clear of the part's own label
        except Exception as e: print('counter near: no anchor', e)
    land = at_f(it['land']) if it.get('land') is not None else at_f(it['at']) + 18
    start = at_f(it['at']); frames = max(K['min_roll_frames'], min(K['max_roll_frames'], land - start))
    start = land - frames
    a, b, dec = float(it.get('from', 0)), float(it['to']), int(it.get('decimals', 0))
    pre, suf = H.escape(it.get('prefix', '')), H.escape(it.get('suffix', ''))
    grp = ',' if it.get('group', not (dec == 0 and 1000 <= b <= 2100 and float(a).is_integer())) else ''
    fmt = lambda v: f'{v:{grp}.{dec}f}'
    out = (f'<div class="item" id="{cid}"><div class="ctr" style="left:{x}px;top:{y}px;width:{K["w"]}px;height:{K["h"]}px">'
           f'<span class="pre">{pre}</span><span class="num" id="{cid}n">{fmt(a)}</span><span class="suf">{suf}</span></div>')
    if it.get('under'): out += f'<div class="under" style="top:{y + K["h"] + 28}px;left:{x + K["w"] / 2 - 540:.0f}px;right:{540 - x - K["w"] / 2:.0f}px">{H.escape(it["under"])}</div>'
    out += '</div>'
    for k in range(frames + 1):
        u = k / frames; v = b - (b - a) * (1 - u) ** 3
        js.append(f"tl.set('#{cid}n',{{textContent:{json.dumps(fmt(v if k < frames else b))}}},{T(start + k)});")
    items_log.append({'kind': 'counter', 'f': land, 'start': start, 'word': it.get('land', it['at']), 'to': b})
    sfx_cands.append((land, 'tick', 3))
    return out, cid, start

def draw_bars(it, sid):
    bid = nid('b'); x, y, w = M['x'], M['y'], M['w']; rows = it['bars']; vmax = max(r['value'] for r in rows)
    h = 150 + 120 * len(rows)
    out = [f'<div class="item" id="{bid}"><div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>']
    if it.get('title'): out.append(lab(it['title'], x + 42, y + 40))
    for k, r in enumerate(rows):
        ry = y + 110 + k * 120; rid = f'{bid}r{k}'; bw = (w - 84) * r['value'] / vmax
        col = ACC if r.get('hot') else '#d8d8d4'
        out.append(f'<div id="{rid}">' + lab(r['name'], x + 42, ry, WHITE, 700) +
                   f'<div class="bar" id="{rid}b" style="left:{x + 42}px;top:{ry + 40}px;width:{bw:.0f}px;background:{col}"></div>'
                   + lab(r.get('text', str(r['value'])), x + w - 42, ry, ACC if r.get('hot') else F['label_grey'], 700, 'end') + '</div>')
        rf = at_f(r.get('at', it['at']))
        tset(f'#{rid}', '{opacity:0}', 0); tset(f'#{rid}', '{opacity:1}', rf)
        js.append(f"tl.fromTo('#{rid}b',{{scaleX:0}},{{scaleX:1,duration:{10 / FPS:.4f},ease:'power3.out'}},{rf / FPS:.4f});")
        items_log.append({'kind': 'bar', 'f': rf, 'word': r.get('at', it['at'])})
        if r.get('hot'): sfx_cands.append((rf, 'tick', 2))
    return ''.join(out) + '</div>', bid

def draw_sources(it, sid):
    qid = nid('q'); x, y, w = M['x'], M['y'], M['w']; rows = it['rows']; h = 150 + 112 * len(rows)
    out = [f'<div class="item" id="{qid}"><div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>',
           lab(it.get('title', 'SOURCES'), x + 42, y + 40)]
    for k, r in enumerate(rows):
        ry = y + 108 + k * 112; rid = f'{qid}r{k}'; ok = r.get('ok', True)
        mark = (f'<svg class="full"><circle cx="{x + 62}" cy="{ry + 26}" r="18" fill="{ACCF if ok else "none"}" stroke="{ACC if ok else "#5d6464"}" stroke-width="3"/>'
                + (f'<path d="M{x + 53} {ry + 27} l7 7 l13 -15" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>' if ok else
                   f'<path d="M{x + 55} {ry + 19} l14 14 M{x + 69} {ry + 19} l-14 14" stroke="#5d6464" stroke-width="3" stroke-linecap="round"/>') + '</svg>')
        name = f'<div class="srcn" style="left:{x + 100}px;top:{ry + 4}px;{"" if ok else "color:#5d6464;text-decoration:line-through;"}">{H.escape(r["name"])}</div>'
        note = lab(r.get('note', ''), x + 100, ry + 52, F['dim'], 500, size=19) if r.get('note') else ''
        cut = '' if ok else lab('CUT: NO SOURCE', x + w - 42, ry + 54, ACC, 700, 'end', size=20)
        out.append(f'<div id="{rid}">{mark}{name}{note}{cut}</div>')
        rf = at_f(r.get('at', it['at'])) + (0 if r.get('at') else 3 * k)
        tset(f'#{rid}', '{opacity:0}', 0); tto(f'#{rid}', '{opacity:0,x:-14}', '{opacity:1,x:0}', rf, 4)
        items_log.append({'kind': 'source', 'f': rf, 'word': r.get('at', it['at'])})
    return ''.join(out) + '</div>', qid

def draw_big(it, sid, centre):
    gid = nid('g'); y = F['slots']['centre_y'] - 110 if centre else LOW
    out = (f'<div class="item" id="{gid}"><div class="big" style="top:{y}px">{H.escape(it["text"])}</div>'
           + (f'<div class="under" style="top:{y + 190}px">{H.escape(it["under"])}</div>' if it.get('under') else '') + '</div>')
    items_log.append({'kind': 'big', 'f': at_f(it['at']), 'word': it['at']}); sfx_cands.append((at_f(it['at']), 'tick', 2))
    return out, gid

def draw_cta(it, sid):
    # a generic send sheet, drawn fresh (no platform branding, no faces: initials only)
    tid = nid('t'); x, y, w = 110, 700, 860; names = it.get('names', ['Sam', 'Priya', 'Alex', 'Jo'])[:4]
    pick = it.get('pick', 0); pf = at_f(it.get('pick_at', it['at'])) + (0 if it.get('pick_at') else 8)
    sendf = at_f(it['send_at']) if it.get('send_at') else pf + 14
    av = ''
    for k, n in enumerate(names):
        cx = x + 120 + k * 207
        ring = f'<circle id="{tid}ring" cx="{cx}" cy="{y + 300}" r="74" fill="none" stroke="{ACC}" stroke-width="5"/>' if k == pick else ''
        tick = (f'<g id="{tid}tick"><circle cx="{cx + 50}" cy="{y + 350}" r="22" fill="{ACC}" stroke="#fff" stroke-width="3"/>'
                f'<path d="M{cx + 40} {y + 351} l7 7 l12 -14" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>') if k == pick else ''
        av += (f'<circle cx="{cx}" cy="{y + 300}" r="64" fill="#2a2d2d"/><text x="{cx}" y="{y + 318}" text-anchor="middle" '
               f'font-family="Figtree" font-weight="800" font-size="48" fill="{WHITE}">{H.escape(n[0])}</text>'
               f'<text x="{cx}" y="{y + 410}" text-anchor="middle" font-family="Figtree" font-weight="600" font-size="30" fill="#b9bcbc">{H.escape(n)}</text>{ring}{tick}')
    who = H.escape(it.get('who', ''))
    out = (f'<div class="item" id="{tid}"><div class="sheet" style="left:{x}px;top:{y}px;width:{w}px;height:820px"></div>'
           f'<div class="grab" style="left:{540 - 40}px;top:{y + 22}px"></div>'
           f'<div class="sheett" style="top:{y + 70}px">{H.escape(it.get("title", "Send to"))}</div>'
           f'<div class="search" style="left:{x + 50}px;top:{y + 150}px;width:{w - 100}px">Search</div>'
           f'<svg class="full">{av}</svg>'
           f'<div class="msg" id="{tid}msg" style="left:{x + 50}px;top:{y + 500}px;width:{w - 100}px">{who}</div>'
           f'<div class="send" id="{tid}send" style="left:{x + 50}px;top:{y + 640}px;width:{w - 100}px">Send</div></div>')
    js.append(f"tl.fromTo('#{tid}',{{y:420,opacity:0}},{{y:0,opacity:1,duration:{9 / FPS:.4f},ease:'power3.out'}},{at_f(it['at']) / FPS:.4f});")   # the sheet slides up on its word
    tset(f'#{tid}ring', '{opacity:0}', 0); tset(f'#{tid}tick', '{opacity:0}', 0); tset(f'#{tid}msg', '{opacity:0}', 0)
    tset(f'#{tid}ring', '{opacity:1}', pf); tto(f'#{tid}tick', '{opacity:0,scale:0.5,transformOrigin:"50% 50%"}', '{opacity:1,scale:1}', pf, 4, 'back.out(2)')
    tto(f'#{tid}msg', '{opacity:0,y:10}', '{opacity:1,y:0}', pf + 2, 3)
    mw = it.get('who', '').split(); span = max(1, sendf - 3 - (pf + 2))
    for k in range(len(mw) + 1):
        js.append(f"tl.set('#{tid}msg',{{textContent:{json.dumps(' '.join(mw[:k]))}}},{T(pf + 2 + round(span * k / max(1, len(mw))))});")
    js.append(f"tl.fromTo('#{tid}send',{{scale:1}},{{scale:0.95,duration:{3 / FPS:.4f},yoyo:true,repeat:1,ease:'power2.out'}},{sendf / FPS:.4f});")
    tset(f'#{tid}send', '{background:"%s",color:"#fff"}' % ACC, sendf)
    items_log.append({'kind': 'cta', 'f': at_f(it['at']), 'pick': pf, 'send': sendf, 'word': it['at']})
    sfx_cands.append((sendf, 'send', 3))
    return out, tid

stars = []
import random
rnd = random.Random(7)
for _ in range(F['bg']['stars']):
    stars.append(f'<circle cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(0, 1920)}" r="{rnd.choice(F['bg']['star_r'])}" fill="#cfd6d6" opacity="{rnd.choice([.18, .25, .35, .5])}"/>')

cam = F['camera']; scene_log = []; PILLS = []
for s_i, s in enumerate(scenes):
    sid = f's{s_i}'; f0, f1 = s['_f'], s['_end']; CUR[0] = s['_i']
    kinds = [it['kind'] for it in s['items']]
    has_main = any(k in ('panel', 'bars', 'sources', 'cta') for k in kinds)
    parts = []
    if s.get('pill'):   # top label stays put while the camera moves (his step labels never move)
        PILLS.append(f'<div class="pill" id="{sid}pill" style="visibility:hidden">{H.escape(s["pill"])}</div>')
        tset(f'#{sid}pill', '{visibility:"visible"}', f0); tset(f'#{sid}pill', '{visibility:"hidden"}', f1)
    for it in s['items']:
        k = it['kind']
        if k == 'panel': html, iid = draw_panel(it, sid, any(x in ('counter', 'big') for x in kinds))
        elif k == 'counter': html, iid, cst = draw_counter(it, sid, not has_main)
        elif k == 'bars': html, iid = draw_bars(it, sid)
        elif k == 'sources': html, iid = draw_sources(it, sid)
        elif k == 'big': html, iid = draw_big(it, sid, not has_main)
        elif k == 'cta': html, iid = draw_cta(it, sid)
        else: raise SystemExit(f'unknown item kind: {k}')
        parts.append(html)
        ef = at_f(it['at']) if it.get('at') is not None else f0
        if k == 'counter': ef = min(ef, cst)
        if ef > f0: tset(f'#{iid}', '{opacity:0}', 0); enter(f'#{iid}', ef)
        items_log.append({'kind': k + '_in', 'f': ef, 'word': it.get('at')})
    TRAVEL = R.get('camera_type', 'travel') == 'travel'
    top = s_i * cam['station_step'] if TRAVEL else 0
    body.append(f'<div class="scene" id="{sid}" style="top:{top}px"><div class="cam" id="{sid}c">{"".join(parts)}</div></div>')
    tset(f'#{sid}c', "{x:0,scale:1,opacity:1,filter:'blur(0px)'}", 0); tset(f'#{sid}', '{scale:1,y:0}', 0)   # stable baseline for the camera moves
    if TRAVEL:
        # his build: one space, the camera pushes to the next station on the scene's word (vertical push, 6-25 frames measured)
        trans = 'push' if s_i else 'start'
        if s_i:
            pf = cam['push_frames']
            js.append(f"tl.to('#world',{{y:{-top},duration:{pf / FPS:.4f},ease:'power3.inOut',immediateRender:false}},{f0 / FPS:.4f});")
            js.append(f"tl.to('#world',{{filter:'blur({cam['push_blur']}px)',duration:{pf / 2 / FPS:.4f},ease:'power2.in',immediateRender:false}},{f0 / FPS:.4f});")
            js.append(f"tl.to('#world',{{filter:'blur(0px)',duration:{pf / 2 / FPS:.4f},ease:'power2.out',immediateRender:false}},{(f0 + pf / 2) / FPS:.4f});")
    else:
        trans = s.get('in', 'whip') if s_i else 'cut'   # whip (his 24-68 px over 3-14 frames) or a hard cut
        tset(f'#{sid}', '{visibility:"hidden"}', 0)
        if trans == 'whip' and s_i:
            wf = cam['whip_frames']; px = cam['whip_px']; half = wf // 2; prev = f's{s_i - 1}'
            js.append(f"tl.fromTo('#{prev}c',{{x:0}},{{x:{-px},filter:'blur(6px)',opacity:0.4,immediateRender:false,duration:{half / FPS:.4f},ease:'power2.in'}},{(f0 - half) / FPS:.4f});")
            tset(f'#{sid}', '{visibility:"visible"}', f0); tset(f'#{prev}', '{visibility:"hidden"}', f0)
            js.append(f"tl.fromTo('#{sid}c',{{x:{px},filter:'blur(6px)'}},{{x:0,filter:'blur(0px)',immediateRender:false,duration:{(wf - half) / FPS:.4f},ease:'power2.out'}},{f0 / FPS:.4f});")
        else:
            tset(f'#{sid}', '{visibility:"visible"}', f0)
            if s_i: tset(f'#s{s_i - 1}', '{visibility:"hidden"}', f0)
    if s.get('drift', True):   # the camera never fully stops (his reels: quiet 62%, not 90%)
        js.append(f"tl.fromTo('#{sid}',{{scale:1,y:0}},{{scale:{PACE.get('drift', F['camera']['drift_scale'])},y:{round(PACE.get('drift_rate', F['camera']['drift_rate']) * max(f1 - f0, 1))},immediateRender:false,duration:{max(f1 - f0, 1) / FPS:.4f},ease:'sine.inOut'}},{f0 / FPS:.4f});")
    moves = []
    for mv in s.get('camera', []):
        mf = at_f(mv['at'])
        if mv['move'] == 'punch':
            js.append(f"tl.to('#{sid}c',{{scale:{cam['punch_scale']},duration:{cam['punch_in'] / FPS:.4f},ease:'power2.out'}},{mf / FPS:.4f});")
            js.append(f"tl.to('#{sid}c',{{scale:1,duration:{cam['punch_out'] / FPS:.4f},ease:'power2.out'}},{(mf + cam['punch_in']) / FPS:.4f});")
        elif mv['move'] == 'pullback':
            js.append(f"tl.fromTo('#{sid}c',{{scale:{1 / cam['pullback_ratio']:.4f}}},{{scale:1,immediateRender:false,duration:{cam['pullback_frames'] / FPS:.4f},ease:'power3.out'}},{mf / FPS:.4f});")
        moves.append({'move': mv['move'], 'f': mf, 'word': mv['at']})
    scene_log.append({'id': sid, 'f': f0, 'end': f1, 'in': trans, 'camera': moves, 'kinds': kinds})

# ---------- 4b. 3D layer: Blender frames as video, his labels follow the parts ----------
BG3D = R.get("bg_video"); LABS = []; CUR[0] = 0
if BG3D:
    LB = F.get('label3d', {'size': 27, 'ls': 4, 'stem': 120})
    A3 = json.load(open(os.path.join(RD, R.get('anchors', 'anchors.json'))))
    for li, lb in enumerate(R.get('labels', [])):
        on = at_f(lb['at']); off = at_f(lb['until']) if lb.get('until') else N
        pts = A3[lb['part']]; stem = lb.get('stem', LB['stem']); lid = f'lb{li}'
        LABS.append(f'<div class="l3" id="{lid}" style="visibility:hidden"><div class="l3s" style="height:{stem}px"></div><div class="l3d"></div>'
                    f'<div class="l3t" style="bottom:{stem + 10}px">{H.escape(lb["text"])}</div></div>')
        for f in range(max(on - 1, 0), min(off, len(pts))):
            x, y = pts[f]
            js.append(f"tl.set('#{lid}',{{x:{x},y:{y}}},{T(f)});")
        tset(f'#{lid}', '{visibility:"visible"}', on)
        js.append(f"tl.fromTo('#{lid} .l3s',{{scaleY:0}},{{scaleY:1,duration:{6 / FPS:.4f},ease:'power3.out',immediateRender:false}},{on / FPS:.4f});")
        js.append(f"tl.fromTo('#{lid} .l3t',{{opacity:0,y:12}},{{opacity:1,y:0,duration:{6 / FPS:.4f},ease:'power3.out',immediateRender:false}},{(on + 3) / FPS:.4f});")
        tset(f'#{lid}', '{visibility:"hidden"}', off)
        items_log.append({'kind': 'label3d', 'f': on, 'word': lb['at'], 'text': lb['text']})
    # his small grey tags say what kind of picture each shot is; "tag" may be one or a list (one tag per shot)
    for ti, tg in enumerate(R['tag'] if isinstance(R.get('tag'), list) else ([R['tag']] if R.get('tag') else [])):
        on = at_f(tg['at']); off = at_f(tg['until']) if tg.get('until') else N
        LABS.append(f'<div class="tag3" id="tag3_{ti}" style="visibility:hidden">{H.escape(tg["text"])}</div>')
        tset(f'#tag3_{ti}', '{visibility:"visible"}', on); tset(f'#tag3_{ti}', '{visibility:"hidden"}', off)
    if R.get('source'):   # where a fact comes from, in his small grey tag style, bottom right
        on = at_f(R['source']['at']); off = at_f(R['source']['until']) if R['source'].get('until') else N
        LABS.append(f'<div class="src3" id="src3" style="visibility:hidden">{H.escape(R["source"]["text"])}</div>')
        tset('#src3', '{visibility:"visible"}', on); tset('#src3', '{visibility:"hidden"}', off)

# ---------- 5. captions ----------
cap_html = []
for c, chk in enumerate(CH):
    divs = []
    one = len(chk['lines']) == 1
    for li, ln in enumerate(chk['lines']):
        top = C['base'][li] + (C['one_line_dy'] if one else C['line_dy'][li]) - C['asc']
        spans = ''
        for i in ln:
            t = toks[i]
            box = '<i class="bx"><b class="hd a"></b><b class="hd b"></b></i>' if t['key'] else ''
            emo = (R.get('emoji') or {}).get(t['w'])   # his emoji: one colour emoji just before a boxed key word, about one every 20-40 s (guide section 9)
            emo = f'<span class="wd emo" id="e{i}">{emo}</span> ' if emo else ''
            spans += emo + f'<span class="wd{" key" if t["key"] else ""}" id="w{i}"><span class="tx">{H.escape(t["w"])}</span>{box}</span> '
        divs.append(f'<div class="ln" style="top:{top}px">{spans.strip()}</div>')
    cap_html.append(f'<div class="ch" id="c{c}">{"".join(divs)}</div>')
    tset(f'#c{c}', '{display:"block"}', chk['start']); tset(f'#c{c}', '{display:"none"}', chk['end'])
    ws = chk['words']
    for j, i in enumerate(ws):
        t = toks[i]
        wsel = f'#w{i}' + (f',#e{i}' if (R.get('emoji') or {}).get(t['w']) else '')
        tset(wsel, "{display:'inline-block',opacity:%s,filter:'blur(%dpx)'}" % (C['faint_opacity'], C['faint_blur']), t['f'] - 1)
        tset(wsel, "{opacity:1,filter:'none'}", t['f'])
        if 'box' in t:
            tset(f'#w{i} .bx', '{opacity:1}', t['box'][0]); tset(f'#w{i} .bx', '{opacity:0}', t['box'][1])
        if not t['key'] and j + 1 < len(ws):
            tset(f'#w{i}', "{className:'wd past'}", toks[ws[j + 1]]['f'] - 1)

# ---------- 6. sound cues: sparse, on proof words, none under the hook line ----------
hook_end = next((t['e'] for t in toks if re.search(r'[.!?]$', t['w'])), toks[-1]['e'])
cues = []
for f, kind, pri in sorted(sfx_cands, key=lambda c: (-c[2], c[0])):
    if f / FPS < hook_end: continue
    if any(abs(f - g) / FPS < F['sfx']['min_gap'] for g, _ in cues): continue
    cues.append((f, kind))
cues.sort()
if R.get('sfx') == 'none': cues = []   # the reference reel has no effects (De1g): voice only
if R.get('sfx') == 'ticks':   # his gadget explainers (earshot, 2026-12-12): no loud hits, a faint tick on each picture change, 20+ dB under the voice
    cues = sorted({(at_f(w), 'faint') for w in R.get('ticks', [])})

# ---------- 7. page ----------
dur = N / FPS
K = F['counter']; P = F['pill']
css = f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:{F['bg']['outer']}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse 900px 1200px at 50% 45%,{F['bg']['inner']} 0%,{F['bg']['mid']} 45%,{F['bg']['outer']} 100%)}}
#stars{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
#world{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.scene,.cam,.item,.co{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.cam{{transform-origin:540px 1050px}}
.scene{{transform-origin:540px 510px}}   /* the slow drift grows down from just under the captions, never into them */
.full{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible}}
.panel{{position:absolute;border-radius:{F['panel']['radius']}px;background:linear-gradient(180deg,rgba(60,60,60,.42),rgba(24,24,24,.55));border:{F['panel']['border']};box-shadow:0 40px 80px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.28)}}
.streak{{position:absolute;height:2px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent)}}
.art{{position:absolute;overflow:hidden}}
.lab{{position:absolute;white-space:nowrap;font-family:"{LAB['font']}";letter-spacing:{LAB['ls']}px;text-transform:uppercase}}
.pill{{position:absolute;left:50%;top:{P['y']}px;transform:translateX(-50%);font-family:"{LAB['font']}";font-weight:700;font-size:{P['size']}px;letter-spacing:3px;color:{WHITE};padding:{P['pad']};border:{P['border']};border-radius:999px;background:{P['bg']};white-space:nowrap;text-transform:uppercase}}
.ctr{{position:absolute;border:{K['bw']}px solid #d8d8d4;border-radius:{K['radius']}px;background:{K['bg']};display:flex;align-items:center;justify-content:center;font-family:Figtree;font-weight:800;font-size:{K['digit_size']}px;color:{WHITE};letter-spacing:-1px;font-variant-numeric:tabular-nums}}
.ctr .suf,.ctr .pre{{font-size:{K['suffix_size']}px;color:{ACC};margin:0 6px}}
.under{{position:absolute;left:0;right:0;text-align:center;font-family:Figtree;font-weight:{K['under_weight']};font-size:{K['under_size']}px;color:{K['under_color']}}}
.big{{position:absolute;left:0;right:0;text-align:center;font-family:Figtree;font-weight:800;font-size:170px;color:{WHITE};letter-spacing:-2px}}
.bar{{position:absolute;height:34px;border-radius:6px;transform-origin:0 50%}}
.srcn{{position:absolute;font-family:Figtree;font-weight:700;font-size:36px;color:{WHITE};white-space:nowrap}}
.sheet{{position:absolute;border-radius:44px;background:#151818;border:1.5px solid rgba(120,120,120,.45);box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.2)}}
.grab{{position:absolute;width:80px;height:8px;border-radius:4px;background:#4a4f4f}}
.sheett{{position:absolute;left:0;right:0;text-align:center;font-family:Figtree;font-weight:800;font-size:40px;color:{WHITE}}}
.search{{position:absolute;height:70px;border-radius:20px;background:#232727;font-family:Figtree;font-weight:500;font-size:30px;color:#6f7676;padding:18px 28px}}
.msg{{position:absolute;min-height:90px;border-radius:22px;background:#232727;font-family:Figtree;font-weight:600;font-size:34px;color:{WHITE};padding:22px 28px;line-height:44px}}
.send{{position:absolute;height:100px;border-radius:26px;background:#2c3030;font-family:Figtree;font-weight:800;font-size:40px;color:#9aa0a0;display:flex;align-items:center;justify-content:center}}
.ch{{position:absolute;inset:0;display:none;z-index:5}}
.ln{{position:absolute;left:0;right:0;text-align:center;white-space:nowrap;font-family:"{C['font']}";font-size:{C['size']}px;line-height:{C['lh']}px;letter-spacing:{C['ls']}px}}
.wd{{position:relative;display:none;font-weight:{C['weight']};color:{WHITE};transform:scaleY({C['sy']});transform-origin:50% 100%}}
.wd.past{{font-weight:{C['past_weight']};color:{F['grey']};letter-spacing:{C['past_ls']}px}}
.wd.key{{padding:0 {C['box_px']}px}}
.tx{{position:relative;z-index:1}}
.bx{{position:absolute;inset:{C['box_inset']};border:{C['box_bw']}px solid {ACC};background:{ACCF};opacity:0;z-index:0}}
.hd{{position:absolute;width:{C['handle_d']}px;height:{C['handle_d']}px;border-radius:50%;background:{ACC};border:{C['handle_ring']}px solid #fff}}
.l3{{position:absolute;left:0;top:0;width:0;height:0;z-index:4}}
.l3s{{position:absolute;left:-1px;bottom:0;width:2px;background:#fff;transform-origin:50% 100%;box-shadow:0 0 6px rgba(0,0,0,.7)}}
.l3d{{position:absolute;left:-6px;top:-6px;width:12px;height:12px;border-radius:50%;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.7)}}
.l3t{{position:absolute;left:0;transform:translateX(-50%);white-space:nowrap;font-family:Figtree;font-weight:800;font-size:{F.get('label3d', {}).get('size', 27)}px;letter-spacing:{F.get('label3d', {}).get('ls', 4)}px;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.9),0 0 2px #000}}
.src3{{position:absolute;right:64px;top:1790px;font-family:Figtree;font-weight:500;font-size:26px;color:#a19d97;z-index:4}}
.emo{{font-family:'Apple Color Emoji';font-size:0.85em}}
.tag3{{position:absolute;left:57px;top:1500px;font-family:Figtree;font-weight:500;font-size:26px;color:#a19d97;z-index:4}}
#bg3d{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#top3d{{position:absolute;left:0;top:0;width:1080px;height:640px;background:linear-gradient(180deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.78) 50%,rgba(0,0,0,0) 100%)}}   /* his dark top: the captions always sit on near-black */
.hd.a{{left:-{C['handle_d'] // 2 + 2}px;top:-{C['handle_d'] // 2 + 2}px}} .hd.b{{right:-{C['handle_d'] // 2 + 2}px;bottom:-{C['handle_d'] // 2 + 2}px}}'''
drift = F['bg']['star_drift_px']
page = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@500;600;700;800&family=JetBrains+Mono:wght@500;700&display=block"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur:.4f}" data-width="1080" data-height="1920">
{'<video id="bg3d" src="' + BG3D + '" data-start="0" data-duration="' + f'{dur:.4f}' + '" muted playsinline></video><div id="top3d"></div>' if BG3D else '<svg id="stars">' + "".join(stars) + '</svg>'}
<div id="world">{"".join(body)}</div>
{"".join(PILLS)}{"".join(LABS)}<div id="cw">{"".join(cap_html)}</div>
</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
tl.set('#world',{{y:0,filter:'blur(0px)'}},0);{"" if BG3D else f"tl.fromTo('#stars',{{y:0}},{{y:-{drift},duration:{dur:.4f},ease:'none'}},0);"}
{chr(10).join(js)}
tl.set({{}},{{}},{dur:.4f});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
os.makedirs(os.path.join(RD, 'hf'), exist_ok=True)
open(os.path.join(RD, 'hf', 'index.html'), 'w').write(page)
man = {'frames': N, 'fps': FPS, 'hook_end': hook_end, 'voice_end': voice_end,
       'words': [{'w': t['w'], 's': t['s'], 'e': t['e'], 'sf': t['sf'], 'f': t['f'], 'key': t['key'], 'box': t.get('box'), 'interp': t.get('interp', False)} for t in toks],
       'chunks': [{'start': c['start'], 'end': c['end'], 'lines': [[toks[i]['w'] for i in ln] for ln in c['lines']], 'words': c['words']} for c in CH],
       'scenes': scene_log, 'items': items_log, 'sfx': [{'f': f, 'kind': k} for f, k in cues], 'cta_f': cta_f}
json.dump(man, open(os.path.join(RD, 'manifest.json'), 'w'), indent=1)
print(f'built {N} frames ({dur:.2f} s), {len(CH)} caption chunks, {len(scenes)} scenes, {len(cues)} sound cues')
