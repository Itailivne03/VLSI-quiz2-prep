# Adds ?v=<build> to local scripts and the stylesheet in index.html, so a browser never mixes
# files from two different deploys (GitHub Pages caches each file separately for 10 minutes).
import re, time, sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
v = time.strftime('%Y%m%d%H%M%S')
s = open(p, encoding='utf-8').read()
for f in ['styles.css', 'questions.js', 'path.js', 'general.js', 'engine.js', 'app.js']:
    s = re.sub(r'(["\'])' + re.escape(f) + r'(\?v=[0-9]+)?\1', lambda m: m.group(1) + f + '?v=' + v + m.group(1), s)
s = re.sub(r'<meta name="build" content="[0-9]*">', '', s)
s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="build" content="' + v + '">', 1)
open(p, 'w', encoding='utf-8').write(s)
print('stamped', v)
