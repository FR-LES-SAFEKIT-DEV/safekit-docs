import glob, json
files = sorted(glob.glob('assets/images/*/*.svg'))
urls = ['file:///C:/mypython/hugo/safekit-docs/' + f.replace('\\', '/') for f in files]
html = '''<!doctype html><meta charset="utf-8"><body><pre id="out">RUNNING</pre>
<iframe id="fr" style="width:1600px;height:3000px;border:0"></iframe>
<script>
const urls = %s;
const res = [];
const fr = document.getElementById('fr');
let i = 0;
function next() {
  if (i >= urls.length) { document.getElementById('out').textContent = 'DONE' + JSON.stringify(res); return; }
  fr.onload = () => {
    try {
      const d = fr.contentDocument, root = d.documentElement, rr = root.getBoundingClientRect();
      const bad = [];
      d.querySelectorAll('text').forEach(t => {
        const r = t.getBoundingClientRect();
        if (r.width === 0) return;
        const m = Math.min(r.left - rr.left, rr.right - r.right);
        if (m < 8) bad.push([encodeURIComponent((t.textContent || '').trim().slice(0, 30)), Math.round(m), Math.round(r.top - rr.top)]);
      });
      if (bad.length) res.push([urls[i], bad]);
    } catch (e) { res.push([urls[i], 'ERR ' + e]); }
    i++; setTimeout(next, 0);
  };
  fr.src = urls[i];
}
next();
</script>''' % json.dumps(urls)
open('chk.html', 'w', encoding='utf-8').write(html)
