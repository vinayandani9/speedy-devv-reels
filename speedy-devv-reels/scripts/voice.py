# Voice-over with Deepgram (default Aura-2 Orion, the person 2026-12-08). By default the WHOLE script is voiced in one request (or a few
# chunks under Deepgram's 2,000-character limit, split at sentence ends), so pace, pitch and loudness stay one continuous read.
# different takes stitched together. Each chunk is checked word by word with Whisper and redone up to 3 times if it drifts from
# the script; then the whole voice is loudness-levelled. split=sentences brings back the old one-sentence-at-a-time mode (only
# for a sentence Whisper keeps failing). Also writes an mp3 next to the wav.
#
#   python3 voice.py full <script.txt> <out.wav> [voice=aura-2-orion-en] [speed=1.2] [split=sentences] [whisper=http://127.0.0.1:3900] (old: voice=kelsey expr=2 uses Flux) [prompt="names Whisper should know"]
#   python3 voice.py tail <words.json> <voice.wav> <first_word_index> "<new text>" <out.wav> [same options]
#       tail: keeps the voice up to word first_word_index-1 and re-voices everything after it with the new text
#       (the usual case: a new CTA). Writes <out>.wav/.mp3 and <out>_words.json with the spliced word timings.
#   python3 voice.py pauses <voice.wav> <words.json> <out.wav> after="desk,last,left#2,it" [secs=0.4]
#       pauses: his reels breathe between sentences (De1g: 12 pauses of 0.3-0.4 s); Orion barely pauses. Adds secs of
#       silence in the gap after each listed word (matched in order, punctuation ignored, word#2 for a repeat), no new request.
#       Writes <out>_words.json: the input word times shifted by the silence before them (use it as words.json).
#
# Key: ~/.config/deepgram/key (read only into the auth header, never printed). Whisper: http://127.0.0.1:3900.
import json, os, re, subprocess, sys, difflib, urllib.request, urllib.parse, urllib.error
MODE = sys.argv[1]
opts = dict(a.split('=', 1) for a in sys.argv[2:] if '=' in a and not a.startswith(('/', '.')))
pos = [a for a in sys.argv[2:] if not ('=' in a and not a.startswith(('/', '.')))]
VOICE, EXPR, SPEED = opts.get('voice', 'aura-2-orion-en'), opts.get('expr', '2'), opts.get('speed', '1.2')   # default voice: Aura-2 Orion
PROMPT = opts.get('prompt', '')
WHISPER = opts.get('whisper', os.environ.get('WHISPER_URL', 'http://127.0.0.1:3900')).rstrip('/')   # a local Whisper server (OpenAI-style API)
SPLIT = opts.get('split', 'whole')
KEY = open(os.path.expanduser('~/.config/deepgram/key')).read().strip()
NUM = {'10': 'ten', '11': 'eleven', '21': 'twentyone'}
def norm(s):
    s = s.replace('D.M.', 'DM').replace('D M', 'DM')
    return [NUM.get(x, x) for x in (re.sub(r'[^a-z0-9]', '', w.lower().replace('-', '')) for w in s.split()) if x]

def quiet_point(wav, t0, t1):
    """The quietest 10 ms in [t0, t1] (Whisper's word ends run early, so its midpoint can fall inside a sounding word:
    2026-12-12 every pause on the mouse reel was cut in at -14 to -27 dB and chopped the word). Returns its centre in seconds."""
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{max(0, t0):.3f}', '-to', f'{t1:.3f}', '-i', wav, '-ac', '1', '-ar', '48000', '-f', 's16le', '-'], capture_output=True).stdout
    import array; x = array.array('h', raw); n = 480
    if len(x) < n: return (t0 + t1) / 2
    best, bi = None, 0
    for k in range(0, len(x) - n, 120):
        e = sum(v * v for v in x[k:k + n])
        if best is None or e < best: best, bi = e, k
    return max(0, t0) + (bi + n / 2) / 48000

def speak(sentence, path):
    if VOICE.startswith('aura-'):   # Aura-2 voices: v1 endpoint, no expressivity
        url = 'https://api.deepgram.com/v1/speak?' + urllib.parse.urlencode(
            {'model': VOICE, 'encoding': 'linear16', 'sample_rate': 48000, 'container': 'wav', 'speed': SPEED})
    else:                           # Flux voices (the old default, e.g. voice=kelsey)
        url = 'https://api.deepgram.com/v2/speak?' + urllib.parse.urlencode(
            {'model': f'flux-{VOICE}-en', 'encoding': 'linear16', 'sample_rate': 48000, 'container': 'wav',
             'expressivity': EXPR, 'speed': SPEED})
    req = urllib.request.Request(url, data=json.dumps({'text': sentence}).encode(),
                                 headers={'Authorization': 'Token ' + KEY, 'Content-Type': 'application/json'})
    for attempt in range(5):   # Deepgram sometimes answers 503/429 for a moment (2026-12-08): wait and retry
        try:
            open(path, 'wb').write(urllib.request.urlopen(req, timeout=180).read()); return
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or attempt == 4: raise
            import time; print(f'Deepgram {e.code}, retrying in {10 * (attempt + 1)} s'); time.sleep(10 * (attempt + 1))

def whisper(path, words=False):
    cmd = ['curl', '-s', '-m', '900', WHISPER + '/v1/audio/transcriptions', '-F', f'file=@{path}',
           '-F', 'model=whisper-1', '-F', 'language=en']
    if PROMPT: cmd += ['--form-string', f'prompt={PROMPT}']
    if words: cmd += ['-F', 'response_format=verbose_json', '-F', 'timestamp_granularities[]=word']
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    if not out.strip():   # Voice Studio closed, or Whisper timed out (a 100 s read took about 3 min on 2026-12-08)
        sys.exit(f'Whisper gave no answer at {WHISPER}. Is your Whisper server running? A long take can need several minutes.')
    return json.loads(out)

def trim(src, dst, pad=0.0):
    af = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
    if pad: af += f',apad=pad_dur={pad}'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', af, '-ar', '48000', '-ac', '1', dst], check=True)

def best_take(sentence, tmp, tag, tries=4):
    best = None
    for k in range(tries):
        p = os.path.join(tmp, f'{tag}_{k}.wav'); speak(sentence, p)
        t = p.replace('.wav', '_t.wav'); trim(p, t)
        heard = whisper(t).get('text', '')
        score = difflib.SequenceMatcher(None, norm(sentence), norm(heard)).ratio()
        if best is None or score > best[0]: best = (score, t, heard)
        if score >= 0.97: break
    print(f'{tag} {best[0]:.2f} try {k + 1}: {sentence[:60]}' + ('' if best[0] >= 0.97 else f'   HEARD: {best[2]}'))
    return best[1]

def mp3(wav): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '192k', wav[:-4] + '.mp3'], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def concat(parts, out, pad_end=0.0):
    lst = out + '.list.txt'
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    af = ['-af', f'apad=pad_dur={pad_end}'] if pad_end else []
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, *af, '-c:a', 'pcm_s16le', out], check=True)
    os.remove(lst)

if MODE == 'full':
    text_file, out = pos[0], pos[1]
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), 'vo_parts'); os.makedirs(tmp, exist_ok=True)
    text = open(text_file).read().strip()
    sents = [s.strip() for s in re.split(r'(?<=[.?!])\s+', text) if s.strip()]
    if SPLIT == 'sentences': chunks = sents
    else:                                   # whole read: as few requests as Deepgram allows (2,000 chars each)
        chunks, cur = [], ''
        for s in sents:
            if cur and len(cur) + 1 + len(s) > 1800: chunks.append(cur); cur = s
            else: cur = (cur + ' ' + s).strip()
        if cur: chunks.append(cur)
    parts = []
    for i, s in enumerate(chunks):
        t = best_take(s, tmp, f'c{i:02d}' if SPLIT != 'sentences' else f's{i:02d}', 3 if SPLIT != 'sentences' else 4)
        g = t.replace('_t.wav', '_g.wav'); trim(t, g, 0.18); parts.append(g)
    raw = out[:-4] + '_raw.wav'; concat(parts, raw)
    # one loudness for the whole voice (-16 LUFS; compose's limiter sets the final peak)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=7', '-ar', '48000', '-ac', '1',
                    '-c:a', 'pcm_s16le', out], check=True); os.remove(raw); mp3(out)
    print(f'{len(chunks)} request(s) ({SPLIT})')
    print('voice', out, round(dur(out), 2), 's')
elif MODE == 'tail':
    words_json, voice_wav, first, new_text, out = pos[0], pos[1], int(pos[2]), pos[3], pos[4]
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), 'vo_parts'); os.makedirs(tmp, exist_ok=True)
    W = json.load(open(words_json))
    cut = W['words'][first - 1]['end'] + 0.18
    take = best_take(new_text, tmp, 'tail')
    head = os.path.join(tmp, 'head.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', voice_wav, '-t', f'{cut:.3f}', '-ar', '48000', '-ac', '1', head], check=True)
    concat([head, take], out, 0.25); mp3(out)
    tw = whisper(take, words=True).get('words', [])
    W['words'] = W['words'][:first] + [{'word': w['word'].strip(), 'start': round(w['start'] + cut, 2), 'end': round(w['end'] + cut, 2)} for w in tw]
    json.dump(W, open(out[:-4] + '_words.json', 'w'))
    print('cut at', round(cut, 2), 'voice', round(dur(out), 2), 's, words', len(W['words']))
elif MODE == 'pauses':
    voice_wav, words_json, out = pos[0], pos[1], pos[2]
    secs = float(opts.get('secs', '0.4')); after = [a for a in opts.get('after', '').split(',') if a]
    W = json.load(open(words_json))['words']; cuts, i = [], 0
    nw = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    for a in after:   # punctuation ignored; "left#2" = the 2nd "left" after the previous pause
        a, n = (a.split('#') + ['1'])[:2]
        for _ in range(int(n)):
            while i < len(W) - 1 and nw(W[i]['word']) != nw(a): i += 1
            if i >= len(W) - 1: raise SystemExit(f'pause word "{a}" not found in order')
            i += 1
        cuts.append(quiet_point(voice_wav, W[i - 1]['end'] - 0.08, W[i]['start'] + 0.05))
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), 'vo_parts'); os.makedirs(tmp, exist_ok=True)
    bounds = [0.0] + cuts + [dur(voice_wav)]; parts = []
    for k in range(len(bounds) - 1):
        seg = os.path.join(tmp, f'pz_{k}.wav')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{bounds[k]:.3f}', '-to', f'{bounds[k + 1]:.3f}', '-i', voice_wav,
                        '-af', (f'afade=t=in:st=0:d=0.008,' if k else '') + (f'areverse,afade=t=in:st=0:d=0.008,areverse,' if k < len(bounds) - 2 else '') + f'apad=pad_dur={secs if k < len(bounds) - 2 else 0}', '-ar', '48000', '-ac', '1', seg], check=True)
        parts.append(seg)
    lst = os.path.join(tmp, 'pz.txt'); open(lst, 'w').write(''.join(f"file '{q}'\n" for q in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True); mp3(out)
    WJ = json.load(open(words_json))   # word times move by the silence inserted before them (Whisper would glue words across it)
    WJ['words'] = [dict(w, start=round(w['start'] + secs * sum(c < w['start'] for c in cuts), 2), end=round(w['end'] + secs * sum(c < w['start'] for c in cuts), 2)) for w in W]
    json.dump(WJ, open(out[:-4] + '_words.json', 'w'))
    print(f'{len(cuts)} pauses of {secs} s added; voice {dur(out):.2f} s (still 1 request); word times in {out[:-4]}_words.json')
