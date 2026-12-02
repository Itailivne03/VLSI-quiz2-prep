import json, re, html
from PIL import Image
L = json.load(open('/home/claude/v2src/lines.json'))
H = open('/home/claude/v2src/bank2_bbox.html', encoding='utf-8').read()
# words per page
words = {}
for pi, pg in enumerate(re.split(r'<page ', H)[1:], start=1):
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', pg):
        words.setdefault(pi, []).append((float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), html.unescape(m.group(5))))
S = 200 / 72
X0, X1 = 48, 548
qs = {}; cur = None
for ln in L:
    m = re.match(r'^Question (\d+)$', ln[4])
    if m: cur = int(m.group(1)); qs[cur] = []
    if cur: qs[cur].append(ln)
out = {}
def crop(page, x0, y0, x1, y1, path):
    im = Image.open(f'pages/p-{page:02d}.png')
    box = tuple(int(round(v * S)) for v in (x0, y0, x1, y1))
    c = im.crop(box).convert('RGB')
    # trim white columns on the right
    px = c.load(); w, h = c.size
    right = w
    while right > 10 and all(px[right - 1, y][0] > 245 and px[right - 1, y][1] > 245 for y in range(0, h, 2)): right -= 1
    c = c.crop((0, 0, min(w, right + 12), h))
    c.save(path, 'WEBP', quality=88)
    return c.size
for q, ls in sorted(qs.items()):
    ai = next(i for i, l in enumerate(ls) if l[4].startswith('Answer:'))
    page = ls[0][0]
    assert ls[ai][0] == page, q
    q_top, ans_top = ls[0][1], ls[ai][1]
    labs = sorted([w for w in words[page] if re.fullmatch(r'[A-F]\.', w[4]) and 64 < w[0] < 78 and q_top < w[1] < ans_top], key=lambda w: w[1])
    letters = [w[4][0] for w in labs]
    assert letters == [chr(65 + i) for i in range(len(letters))], (q, letters)
    crop(page, X0, q_top - 4, X1, labs[0][1] - 3, f'out/{q:02d}-stem.webp')
    opts = {}
    for k, w in enumerate(labs):
        bot = labs[k + 1][1] - 1.5 if k + 1 < len(labs) else ans_top - 3
        crop(page, w[2] + 2.5, w[1] - 2, X1, bot, f'out/{q:02d}-opt-{w[4][0]}.webp')
        opts[w[4][0]] = f'assets/questions/{q:02d}-opt-{w[4][0]}.webp'
    out[q] = {'stem': f'assets/questions/{q:02d}-stem.webp', 'opts': opts}
json.dump(out, open('shuffle.json', 'w'), indent=0)
print(len(out), 'questions;', sum(len(v['opts']) for v in out.values()), 'options')
