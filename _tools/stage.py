"""Put frames into the app. usage: python3 stage.py <frames_dir> <id> [<id> ...]
Reads <frames_dir>/<id>0.jpg, <id>1.jpg, ...; writes img/<id>-<k>-<sha1[:8]>.jpg, updates PHOTOS in index.html,
and git-removes the id's old image files."""
import sys, os, re, json, glob, hashlib, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_dir, ids = sys.argv[1], sys.argv[2:]
P = os.path.join(R, 'index.html'); s = open(P, encoding='utf-8').read()
m = re.search(r'^const PHOTOS = (\{.*\});$', s, re.M); photos = json.loads(m.group(1))
for ex in ids:
    fs = sorted(glob.glob(f'{src_dir}/{ex}[0-9].jpg'), key=lambda f: int(re.search(r'(\d)\.jpg$', f).group(1)))
    assert fs, f'no frames for {ex}'
    old = photos.get(ex, {}).get('src', [])
    new = []
    for k, f in enumerate(fs):
        b = open(f, 'rb').read(); h = hashlib.sha1(b).hexdigest()[:8]
        rel = f'img/{ex}-{k}-{h}.jpg'; open(os.path.join(R, rel), 'wb').write(b); new.append(rel)
    w, h = Image.open(fs[0]).size
    photos[ex] = {**{k: v for k, v in photos.get(ex, {}).items() if k not in ('src', 'w', 'h')}, 'src': new, 'w': w, 'h': h}
    for o in old:
        if o not in new and os.path.exists(os.path.join(R, o)): subprocess.run(['git', '-C', R, 'rm', '-q', o])
    subprocess.run(['git', '-C', R, 'add'] + new)
    print('staged', ex, len(new), 'frames')
s = s[:m.start(1)] + json.dumps(photos, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
open(P, 'w', encoding='utf-8').write(s)
