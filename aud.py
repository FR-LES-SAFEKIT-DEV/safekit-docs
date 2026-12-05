import glob, re, os, json, statistics
import xml.etree.ElementTree as ET
from PIL import ImageFont
F = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 100)
def width(t, size):
    return sum(size if ord(c) > 0x2E80 else F.getlength(c) * size / 100 for c in t) * 1.04
NS = '{http://www.w3.org/2000/svg}'
def tr(g):
    m = re.search(r'translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)', g or '')
    return (float(m.group(1)), float(m.group(2))) if m else (0, 0)
def analyse(f):
    r = {'file': f}
    try:
        root = ET.parse(f).getroot()
    except Exception as e:
        r['error'] = str(e); return r
    vb = [float(v) for v in root.get('viewBox').split()]
    r['vb'] = vb
    css = {}
    for st in root.iter(NS + 'style'):
        for m in re.finditer(r'\.([\w-]+)\s*\{([^}]*)\}', st.text or ''):
            fs = re.search(r'font-size:\s*([\d.]+)px', m.group(2))
            if fs: css[m.group(1)] = float(fs.group(1))
    sizes, over = [], []
    def walk(el, dx, dy):
        for ch in el:
            if ch.tag == NS + 'defs': continue
            tx, ty = tr(ch.get('transform'))
            if ch.tag == NS + 'text':
                txt = ''.join(ch.itertext()).strip()
                if txt:
                    st = ch.get('style') or ''
                    m = re.search(r'font-size:\s*([\d.]+)px', st)
                    size = float(m.group(1)) if m else None
                    if size is None:
                        for c in (ch.get('class') or '').split():
                            if c in css: size = css[c]
                    if size is None: size = 16
                    sizes.append(size)
                    x = float(ch.get('x', 0)) + dx + tx
                    w = width(txt, size)
                    a = ch.get('text-anchor', 'start')
                    if a == 'middle': lo, hi = x - w / 2, x + w / 2
                    elif a == 'end': lo, hi = x - w, x
                    else: lo, hi = x, x + w
                    if lo < vb[0] - 2 or hi > vb[0] + vb[2] + 2:
                        over.append((txt[:40], round(lo - vb[0]), round(hi - vb[0] - vb[2])))
            else:
                walk(ch, dx + tx, dy + ty)
    walk(root, 0, 0)
    r['n'] = len(sizes)
    if sizes:
        r['min'] = min(sizes) * 340 / vb[2]
        r['med'] = statistics.median(sizes) * 340 / vb[2]
    r['over'] = over
    return r
res = [analyse(f) for f in sorted(glob.glob('assets/images/*/*.svg'))]
json.dump(res, open('audit_tmp.json', 'w'))
bad = [r for r in res if 'error' in r]
print('files', len(res), 'xml errors', len(bad))
for r in bad: print(' ', r['file'], r['error'][:80])
en = [r for r in res if '\\en\\' in r['file']]
print('EN', len(en))
for r in sorted(en, key=lambda r: r.get('min', 99)):
    print(os.path.basename(r['file']), 'vb', int(r['vb'][2]), int(r['vb'][3]), 'min %.1f med %.1f' % (r.get('min', 0), r.get('med', 0)), 'over', len(r['over']))
ov = [r for r in res if r['over'] and 'error' not in r]
print('files with overflow', len(ov))
from collections import Counter
print(Counter(os.path.basename(r['file']) for r in ov).most_common(40))
# language consistency
names = Counter(os.path.basename(f) for f in glob.glob('assets/images/*/*.svg'))
print('missing langs', [(n, c) for n, c in names.items() if c != 12])
vbs = {}
for r in res:
    if 'vb' in r: vbs.setdefault(os.path.basename(r['file']), set()).add(tuple(r['vb']))
print('vb mismatch', [n for n, v in vbs.items() if len(v) > 1])
