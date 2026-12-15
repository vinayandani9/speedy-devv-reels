# Checks a drafted reel script against its source and its style.
#   python3 script_check.py <script.md> [source.txt ...] [wpm=230] [n=6] [allow="Claude,LinkedIn,..."] [facts=<facts file>]
# Reports:
#  - spoken words and estimated length at the style's pace (the TTS reads about 225-245 wpm)
#  - shared runs of n+ words with any source transcript (rephrase fully; names in `allow` don't count)
#  - numbers in the script that don't appear in the facts file (each number needs a source or a * mark)
# The spoken lines are read from the "Line" column of the script table, or from every non-heading line if there is no table.
import re, sys
args = [a for a in sys.argv[1:] if '=' not in a]; opts = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
script, sources = args[0], args[1:]
WPM = float(opts.get('wpm', 230)); N = int(opts.get('n', 6))
allow = {w.strip().lower() for w in opts.get('allow', '').split(',') if w.strip()}
text = open(script).read()
rows = [r for r in text.split('\n') if r.startswith('|') and not set(r) <= set('|-: ')]
lines = []
if rows:
    head = [c.strip().lower() for c in rows[0].strip('|').split('|')]
    li = next((k for k, h in enumerate(head) if 'line' in h), None)   # "Line", "Our line (spoken)", ...
    if li is not None:
        for r in rows[1:]:
            c = [x.strip() for x in r.strip('|').split('|')]
            if len(c) > li: lines.append(c[li])
spoken = ' '.join(lines) if lines else text
words = lambda t: re.findall(r"[a-z0-9']+", t.lower())
sw = words(spoken)
print(f'spoken words {len(sw)}, about {len(sw) / WPM * 60:.0f} s at {WPM:.0f} wpm')
for src in sources:
    tw = words(open(src).read()); grams = {tuple(tw[i:i + N]) for i in range(len(tw) - N + 1)}
    hits, i = [], 0
    while i <= len(sw) - N:
        g = tuple(sw[i:i + N])
        if g in grams and not all(w in allow for w in g):
            j = i + N
            while j < len(sw) and tuple(sw[j - N + 1:j + 1]) in grams: j += 1
            hits.append(' '.join(sw[i:j])); i = j
        else: i += 1
    print(f'overlap with {src.split("/")[-1]} ({N}+ words):', hits if hits else 'none')
if 'facts' in opts:
    facts = open(opts['facts']).read()
    nums = sorted(set(re.findall(r'\b\d[\d,.]*[kKx%]?', spoken)))
    missing = [n for n in nums if n.rstrip('xX%kK').replace(',', '') not in facts.replace(',', '')]
    print('numbers without a source in the facts file:', missing if missing else 'none')
