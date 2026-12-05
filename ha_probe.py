import re, glob, sys
for f in sorted(glob.glob('assets/images/*/high-availability-architectures-and-best-practices.svg')):
    s = open(f, encoding='utf-8').read()
    body = s[s.index('</defs>'):]
    ts = re.findall(r'<text\b([^>]*)>(.*?)</text>', body, re.S)
    print(f.split('\\')[-2], len(ts), re.search(r'viewBox="([^"]*)"', s).group(1))
    if f.split('\\')[-2] in ('fr', 'de', 'ar', 'ja'):
        for a, t in ts:
            print('   ', ascii(re.sub(r'\s+', ' ', a)[:90]), ascii(t[:60]))
