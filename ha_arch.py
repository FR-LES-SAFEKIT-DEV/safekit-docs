import re, glob, math, html
from PIL import ImageFont
FONT = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 100)
SIZES = {'title': 30, 'subtitle': 21, 'section': 29, 'section-small': 23, 'label': 23, 'detail': 20, 'small': 18}
W = 560

def tw(t, size):
    t = html.unescape(t)
    w = 0
    for c in t:
        w += size if ord(c) > 0x2E80 else FONT.getlength(c) * size / 100
    return w * 1.04

def wrap(t, size, maxw, nospace):
    if tw(t, size) <= maxw:
        return [t]
    lines, cur = [], ''
    units = list(t) if nospace else t.split(' ')
    for u in units:
        cand = cur + u if nospace else (cur + ' ' + u if cur else u)
        if cur and tw(cand, size) > maxw:
            lines.append(cur)
            cur = u
        else:
            cur = cand
    lines.append(cur)
    return lines

def arrow(x0, y0, x1, y1, L=10):
    a = math.atan2(y1 - y0, x1 - x0)
    def p(da):
        return x1 - L * math.cos(a + da), y1 - L * math.sin(a + da)
    (ax, ay), (bx, by) = p(0.5), p(-0.5)
    return 'M%d %dL%d %dM%.1f %.1fL%d %dL%.1f %.1f' % (x0, y0, x1, y1, ax, ay, x1, y1, bx, by)

def build(f):
    lang = f.split('\\')[-2]
    nospace = lang in ('ja', 'zh-hans')
    s = open(f, encoding='utf-8', newline='').read()
    head = s[:s.index('<defs>')]
    defs = s[s.index('<defs>'):s.index('</defs>') + 7]
    body = s[s.index('</defs>'):]
    rule = re.search(r'text \{[^}]*\}', defs).group(0)
    rule = re.sub(r'\s*text-anchor:[^;]*;', '', rule)
    css = '<style>\n      %s\n' % rule
    for k, v in SIZES.items():
        css += '      .%s { font-size: %dpx; font-weight: 700; }\n' % (k, v)
    css += '      .white { fill: #fff; }\n      .blue { fill: #1762b3; }\n      .green { fill: #16834a; }\n    </style>'
    defs = re.sub(r'<style>.*?</style>', lambda m: css, defs, flags=re.S)
    els = re.findall(r'<text\b([^>]*)>(.*?)</text>', body, re.S)
    items = []
    for a, t in els:
        cls = re.search(r'class="([^"]*)"', a).group(1)
        x = re.search(r' x="([\d.]+)"', a).group(1)
        y = float(re.search(r' y="([\d.]+)"', a).group(1))
        t = re.sub(r'<[^>]+>', '', t).strip()
        if items and items[-1]['cls'] == cls and items[-1]['x'] == x and 20 <= y - items[-1]['y'] <= 30:
            prev = items[-1]['t']
            if nospace:
                items[-1]['t'] = prev + t
            elif prev.endswith('-'):
                items[-1]['t'] = (prev[:-1] if t[:1].islower() else prev) + t
            else:
                items[-1]['t'] = prev + ' ' + t
            items[-1]['y'] = y
        else:
            items.append({'cls': cls, 'x': x, 'y': y, 't': t})
    assert len(items) == 25, (lang, len(items))
    T = [i['t'] for i in items]
    rtl = 'direction="rtl"' in els[0][0]
    extra = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ''
    out = []

    def put(cls, text, cx, y, maxw, lh=None, size=None, last=False, shrink=False, extra_cls=''):
        sz = size or SIZES[cls.split()[0]]
        if shrink and tw(text, sz) > maxw:
            sz = max(14, math.floor(sz * maxw / tw(text, sz)))
        lines = wrap(text, sz, maxw, nospace)
        lh = lh or round(sz * 1.2)
        y0 = y - (len(lines) - 1) * lh if last else y
        st = ' style="font-size:%dpx"' % sz if sz != SIZES[cls.split()[0]] else ''
        for k, ln in enumerate(lines):
            out.append('<text class="%s" x="%s" y="%s" text-anchor="middle"%s%s>%s</text>' % (cls, cx, round(y0 + k * lh), extra, st, ln))
        return len(lines)

    CX = 280
    # title
    sz = SIZES['title']
    if tw(T[0], sz) > 520:
        sz = max(24, math.floor(sz * 520 / tw(T[0], sz)))
    n = put('title', T[0], CX, 45, 520, size=sz, lh=36)
    y = 45 + 36 * (n - 1)
    n = put('subtitle', T[1], CX, y + 34, 520, lh=26)
    y = y + 34 + 26 * (n - 1) + 26

    def info_box(py, ix, icon_svg_a, textA, cb_text, color):
        # returns box height
        lines = wrap(cb_text, SIZES['detail'], 370, nospace)
        n = len(lines)
        h = 62 + 27 * n + 16
        out.append('<rect x="40" y="%d" width="480" height="%d" rx="12" fill="#fff" stroke="%s" stroke-width="2"/>' % (py, h, color))
        out.append(icon_svg_a)
        put('label', textA, 300, py + 38, 380, shrink=True)
        first = py + 62 + 20
        cy = first - 7 + (n - 1) * 27 / 2
        out.append('<use href="#check" x="75" y="%.1f" transform="translate(0,0)"/>' % cy)
        put('detail', cb_text, 300, first, 370, lh=27)
        return h

    # Backend panel
    p = int(y)
    pstart = len(out)
    out.append('@@PANEL1@@')
    put('section', T[2], CX, p + 42, 480)
    put('section-small', T[3], CX, p + 72, 480)
    out.append('<rect x="204" y="%d" width="152" height="38" rx="9" fill="#1762b3"/>' % (p + 90))
    put('detail white', T[4], CX, p + 115, 140, shrink=True)
    out.append('<path d="M204 %dL150 %dV%d" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (p + 118, p + 146, p + 178))
    out.append('<path d="M150 %dm-7-8 7 8 7-8" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" transform="translate(0,0)"/>' % (p + 178))
    out.append('<path d="M356 %dL410 %dV%d" fill="none" stroke="#1762b3" stroke-width="3" stroke-dasharray="7 5" stroke-linecap="round" stroke-linejoin="round"/>' % (p + 118, p + 146, p + 178))
    out.append('<path d="M410 %dm-7-8 7 8 7-8" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (p + 178))
    put('small blue', T[5], CX, p + 212, 160, lh=22)
    out.append('<use href="#server" x="106" y="%d"/><use href="#server" x="366" y="%d"/>' % (p + 185, p + 185))
    put('detail', T[6], 150, p + 283, 200, shrink=True)
    put('detail', T[7], 410, p + 283, 200, shrink=True)
    out.append('<use href="#database" x="120" y="%d"/><use href="#database" x="380" y="%d"/>' % (p + 305, p + 305))
    put('small green', T[8], CX, p + 318, 160, lh=22, last=True)
    out.append('<path d="M196 %dh168m-168 0 9-7m-9 7 9 7m159-7-9-7m9 7-9 7" fill="none" stroke="#20a05a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (p + 332))
    n1 = put('small', T[9], 150, p + 384, 230, lh=22)
    n2 = put('small', T[10], 410, p + 384, 230, lh=22)
    by = p + 384 + 22 * (max(n1, n2) - 1) + 24
    db_icon = '<use href="#database" x="52" y="%d" transform="translate(0,0)"/>' % (by + 4)
    h = info_box(by, 75, '<g transform="translate(54,%d) scale(.7)"><use href="#database"/></g>' % (by + 12), T[11], T[12], '#368de0')
    ph = by + h + 20 - p
    out[pstart] = '<rect x="20" y="%d" width="520" height="%d" rx="15" fill="#f8fbff" stroke="#368de0" stroke-width="3"/>' % (p, ph)
    y = p + ph + 20

    # Frontend panel
    p = int(y)
    pstart = len(out)
    out.append('@@PANEL2@@')
    put('section', T[13], CX, p + 42, 480)
    put('section-small', T[14], CX, p + 72, 480)
    out.append('<rect x="204" y="%d" width="152" height="38" rx="9" fill="#1762b3"/>' % (p + 90))
    put('detail white', T[15], CX, p + 115, 140, shrink=True)
    out.append('<circle cx="280" cy="%d" r="11" fill="#fff" stroke="#1762b3" stroke-width="4"/>' % (p + 160))
    put('detail blue', T[16], 415, p + 158, 230, shrink=True)
    paths = [('M280 %d V%d' % (p + 128, p + 149)), arrow(269, p + 165, 150, p + 227), arrow(280, p + 171, 280, p + 227), arrow(291, p + 165, 410, p + 227)]
    out.append('<path d="%s" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % ' '.join(paths))
    for sx in (106, 236, 366):
        out.append('<use href="#server" x="%d" y="%d"/>' % (sx, p + 235))
    n = put('detail', T[17], CX, p + 335, 480, lh=24)
    by = p + 335 + 24 * (n - 1) + 28
    h = info_box(by, 75, '<g transform="translate(75,%d) scale(.7)"><use href="#globe"/></g>' % (by + 32), T[18], T[19], '#22a35a')
    ph = by + h + 20 - p
    out[pstart] = '<rect x="20" y="%d" width="520" height="%d" rx="15" fill="#f7fcf9" stroke="#22a35a" stroke-width="3"/>' % (p, ph)
    y = p + ph + 20

    # Best practices panel
    p = int(y)
    pstart = len(out)
    out.append('@@PANEL3@@')
    put('section-small', T[20], CX, p + 42, 480)
    icons = [
        '<g transform="translate(%d,%d)"><circle cx="65" cy="849" r="25" fill="#fff" stroke="#1762b3" stroke-width="3"/><path d="M46 849h9l5-12 6 25 6-16h10" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>',
        '<g transform="translate(%d,%d)"><circle cx="347" cy="847" r="25" fill="#fff" stroke="#1762b3" stroke-width="3"/><use href="#database" x="317" y="821" transform="translate(347.5 847) scale(.6) translate(-347.5 -847)"/></g>',
        '<g transform="translate(%d,%d)"><circle cx="651" cy="849" r="25" fill="#fff" stroke="#1762b3" stroke-width="3"/><path d="M651 832v17l11 8" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>',
        '<g transform="translate(%d,%d)"><path d="M940 827l24-8 24 8v17c0 16-9 25-24 32-15-7-24-16-24-32z" fill="#eaf3fc" stroke="#1762b3" stroke-width="3"/><path d="M952 847l8 8 16-17" fill="none" stroke="#1762b3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>',
    ]
    ctr = [(65, 849), (347, 847), (651, 849), (964, 847)]
    texts = [T[21], T[22], T[23], T[24]]
    ry = p + 70
    for k in range(4):
        cy = ry + 28
        out.append(icons[k] % (75 - ctr[k][0], cy - ctr[k][1]))
        ls = wrap(texts[k], SIZES['detail'], 380, nospace)
        first = cy + 7 - (len(ls) - 1) * 12.5
        put('detail', texts[k], 300, first, 380, lh=25)
        ry += 66
    ph = ry - p + 4
    out[pstart] = '<rect x="20" y="%d" width="520" height="%d" rx="15" fill="#fff" stroke="#a9cce9" stroke-width="3"/>' % (p, ph)
    H = p + ph + 20
    head = re.sub(r'width="\d+" height="\d+" viewBox="[^"]*"', 'width="%d" height="%d" viewBox="0 0 %d %d"' % (W, H, W, H), head, count=1)
    res = head + defs + '\n  <rect width="%d" height="%d" fill="#fff"/>\n  ' % (W, H) + '\n  '.join(out) + '\n</svg>\n'
    return res, H

if __name__ == '__main__':
    import sys
    for f in glob.glob('assets/images/*/high-availability-architectures-and-best-practices.svg'):
        s = open(f, encoding='utf-8', newline='').read()
        if 'viewBox="0 0 560 ' in s:
            continue
        res, H = build(f)
        open(f, 'w', encoding='utf-8', newline='').write(res)
        print(f.split('\\')[-2], H)
