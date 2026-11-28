"""Daily image round queue. usage:
  python3 queue.py next [N]          -> next N exercise ids to draw (spec exists, no photo yet, not parked)
  python3 queue.py tried <id> ...    -> record a failed try (2 tries -> parked)
  python3 queue.py done <id> ...     -> record accepted
  python3 queue.py status
  python3 queue.py rejects <export.json>  -> add images Karim marked bad in an app export to the front of the queue
State lives in state.json (committed with each release)."""
import sys, os, re, json, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, 'specs'))
ST = os.path.join(D, 'state.json')
st = json.load(open(ST)) if os.path.exists(ST) else {'tries': {}, 'done': [], 'parked': [], 'rejects': []}
html = open(os.path.join(D, '..', 'index.html'), encoding='utf-8').read()
photos = json.loads(re.search(r'^const PHOTOS = (\{.*\});$', html, re.M).group(1))
specs = []
for m in ['spec_01', 'spec_02', 'spec_03', 'spec_04', 'spec_05', 'spec_06']:
    specs += list(importlib.import_module(m).S)
HARD = ['side_plank_thread', 'm_foam_adductors', 'm_wall_chin_tuck', 'm_scap_cars', 'm_ball_pec', 's_towel_calf',
        'm_foam_hams', 'm_squat_rotation', 's_doorway_rear', 's_sleeper_mod', 'm_hf_pails', 'm_goblet_pry', 'm_atg_split']
def save(): json.dump(st, open(ST, 'w'), indent=1, ensure_ascii=False)
cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'
if cmd == 'next':
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    q = [r for r in st['rejects'] if r not in st['done']]
    q += [i for i in specs if i not in photos and i not in HARD and i not in st['parked'] and i not in q]
    q += [i for i in HARD if i not in photos and i not in st['parked']]   # repeat offenders last
    print(' '.join(q[:n]))
elif cmd == 'tried':
    for i in sys.argv[2:]:
        st['tries'][i] = st['tries'].get(i, 0) + 1
        if st['tries'][i] >= 2 and i not in st['parked']: st['parked'].append(i)
    save()
elif cmd == 'done':
    for i in sys.argv[2:]:
        if i not in st['done']: st['done'].append(i)
        if i in st['rejects']: st['rejects'].remove(i)
    save()
elif cmd == 'rejects':
    d = json.load(open(sys.argv[2]))
    for k, v in d['profile'].get('imgReview', {}).items():
        if v.get('v') == 'bad' and k in photos and v.get('img') == photos[k]['src'][0] and k not in st['rejects']:
            st['rejects'].append(k)
    save(); print(len(st['rejects']), 'rejected images queued first')
else:
    left = [i for i in specs if i not in photos]
    print(f"specs {len(specs)} · without photo {len(left)} · parked {len(st['parked'])} · rejects queued {len(st['rejects'])} · done {len(st['done'])}")
