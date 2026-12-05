import json, os, urllib.parse
from collections import defaultdict
res = json.load(open(os.environ['TEMP'] + '/chk_res.json', encoding='utf-8'))
d = defaultdict(list)
for u, bad in res:
    lang, n = u.split('/images/')[1].split('/')
    d[n].append((lang, [(urllib.parse.unquote(t), m, y) for t, m, y in bad]))
print(len(res), 'files', len(d), 'names')
for n, v in sorted(d.items()):
    print(n, [l for l, _ in v])
    for lang, bad in v[:2]: print('   ', lang, ascii(bad)[:200])
