import json, os, re
W = lambda s: re.findall(r'[^\W_]+', s)
N = lambda w: w != 'I' and w[0].isupper()
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}
i = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
f = [x for x in os.listdir(i) if x.endswith('.in')][0]
d = json.load(open(os.path.join(i, f)))
ml = [w.lower() for w in W(d['message'])]
names = []
for h in d['history']:
    if h.startswith('user: '):
        tw = W(h[6:])
        if any(len(w) >= 3 and w.lower() in ml for w in tw):
            for w in tw:
                if N(w) and w not in names:
                    names.append(w)
r = d['name'] + ', ' + M[d['mood']] + "! i'm still here, listening" + (", thinking of " + ', '.join(names) + '.' if names else '.')
if len(r) > 400:
    r = d['name'] + ', ' + M[d['mood']] + '! ' + ', '.join(names) + ' \u2014 noted.'
    if len(r) > 400:
        r = (d['name'] + ', ' + M[d['mood']] + ' ' + ','.join(names))[:400]
mn = []
for w in W(d['message']):
    if N(w) and w not in mn:
        mn.append(w)
rem = []
cur = ''
for w in mn:
    s = w if not cur else cur + ', ' + w
    if len(s) > 100 and cur:
        rem.append(cur)
        cur = w
    else:
        cur = s
if cur:
    rem.append(cur)
os.makedirs(o, exist_ok=True)
open(os.path.join(o, f[:-3] + '.out'), 'w', encoding='utf-8').write(json.dumps({'reply': r, 'remember': rem}, ensure_ascii=False) + '\n')
