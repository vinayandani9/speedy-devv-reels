# chunks.py <script.txt> : predicts checklist item 25 before the voice is made.
# A caption chunk holds at most 6 words and 38 characters (two lines of 19), so a longer clause is split mid-clause. His track ends 71% of chunks at a clause end.
import math, re, sys
text = open(sys.argv[1]).read().split()
clauses, cur = [], []
for w in text:
    cur.append(w)
    if re.search(r'[,.!?;:]$', w): clauses.append(cur); cur = []
if cur: clauses.append(cur)
n = lambda c: max(math.ceil(len(c) / 6), math.ceil(len(' '.join(c)) / 38))
total = sum(n(c) for c in clauses); share = len(clauses) / total
long = [' '.join(c) for c in clauses if n(c) > 1]
print(f'{len(clauses)} clauses, about {total} caption chunks, {share:.0%} end at a clause end (need 70%+)')
for c in long: print(f'  {len(c.split())} words, {len(c)} characters, will split mid-clause: "{c}"')
print(f'Boxes: mark about 1 chunk in 6 as linking with ~ (about {max(1, round(total / 6))} of {total} here), so 75-95% of chunks are boxed (item 26).')
print('OK' if share >= 0.7 else 'FIX: break long clauses with a comma or a full stop (6 words and 38 characters or fewer each), then run again')
sys.exit(0 if share >= 0.7 else 1)
