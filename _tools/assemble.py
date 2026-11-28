"""Join single-pose images into frames with ONE shared crop box. usage: python3 assemble.py <id> <outdir> img0.png img1.png ...
(repeat a file to reuse a pose, e.g. start pose as frames 1 and 3)"""
import sys, os
import numpy as np
from PIL import Image
ex, out, files = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True)
ims = [Image.open(f).convert('RGB') for f in files]
W = min(i.width for i in ims); H = min(i.height for i in ims)
ims = [i.resize((W, H), Image.LANCZOS) if i.size != (W, H) else i for i in ims]
x0, y0, x1, y1 = W, H, 0, 0
for im in ims:
    a = np.asarray(im).astype(int); bg = np.median(a[:8, :8].reshape(-1, 3), axis=0)
    ys, xs = np.where(np.abs(a - bg).sum(axis=2) > 40)
    if len(xs): x0, y0, x1, y1 = min(x0, xs.min()), min(y0, ys.min()), max(x1, xs.max()), max(y1, ys.max())
m = 24; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m)
fr = [i.crop((x0, y0, x1, y1)) for i in ims]
fr = [f.resize((640, round(f.height * 640 / f.width)), Image.LANCZOS) if f.width > 640 else f for f in fr]
for k, f in enumerate(fr): f.save(f'{out}/{ex}{k}.jpg', quality=88)
w, h = fr[0].size; sh = Image.new('RGB', (w * len(fr) + 10 * (len(fr) - 1), h), 'white')
for k, f in enumerate(fr): sh.paste(f, (k * (w + 10), 0))
sh.save(f'{out}/{ex}_check.jpg', quality=82); print(ex, len(fr), 'frames', w, 'x', h)
