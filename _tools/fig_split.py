"""Split a stacked-panel Figma image into frames.
usage: python3 fig_split.py <png> <id> <n> <outdir>
Panels are found on white gap rows (fallback equal split). Every frame gets the SAME crop box
(union of the figure bounding boxes) so the person does not jump between frames; resized to width 640."""
import sys, os, json
import numpy as np
from PIL import Image
png, ex, n, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
os.makedirs(out, exist_ok=True)
im = Image.open(png).convert('RGB'); a = np.asarray(im).astype(int); H, W = a.shape[:2]
white = (a.min(axis=2) > 246).mean(axis=1) > 0.985
runs, y = [], 0
while y < H:
    if white[y]:
        s = y
        while y < H and white[y]: y += 1
        if s > 20 and y < H - 20 and y - s >= 3: runs.append((s, y))
    else: y += 1
if len(runs) >= n - 1:
    runs = sorted(sorted(runs, key=lambda r: -(r[1] - r[0]))[:n - 1])
    bounds, prev = [], 0
    for s, e in runs: bounds.append((prev, s)); prev = e
    bounds.append((prev, H))
else:
    h = H // n; bounds = [(k * h, (k + 1) * h) for k in range(n)]
panels = [im.crop((0, t, W, b)) for t, b in bounds]
ph = min(p.height for p in panels); panels = [p.crop((0, 0, W, ph)) for p in panels]
bg = np.median(np.asarray(panels[0])[:8, :8].reshape(-1, 3), axis=0)
x0, y0, x1, y1 = W, ph, 0, 0
for p in panels:
    q = np.asarray(p).astype(int); d = np.abs(q - bg).sum(axis=2) > 40
    ys, xs = np.where(d)
    if len(xs): x0, y0, x1, y1 = min(x0, xs.min()), min(y0, ys.min()), max(x1, xs.max()), max(y1, ys.max())
m = 24; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(ph, y1 + m)
bw, bh = x1 - x0, y1 - y0
if bh > bw * 0.85:  # tall content: widen to about 4:3 so the app box is filled
    tw = min(W, int(bh * 4 / 3)); cx = (x0 + x1) // 2; x0 = max(0, min(W - tw, cx - tw // 2)); x1 = x0 + tw
frames = [p.crop((x0, y0, x1, y1)) for p in panels]
frames = [f.resize((640, round(f.height * 640 / f.width)), Image.LANCZOS) if f.width > 640 else f for f in frames]
for k, f in enumerate(frames): f.save(f'{out}/{ex}{k}.jpg', quality=88)
w, h = frames[0].size
sheet = Image.new('RGB', (w * len(frames) + 10 * (len(frames) - 1), h), 'white')
for k, f in enumerate(frames): sheet.paste(f, (k * (w + 10), 0))
sheet.save(f'{out}/{ex}_check.jpg', quality=82)
print(ex, len(frames), 'frames', w, 'x', h)
