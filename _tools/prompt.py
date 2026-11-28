"""Build the Figma stacked-panel prompt for a spec. usage: python3 prompt.py <module> <id>"""
import sys, importlib
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), 'specs'))
STYLE = ('a smooth light-grey 3D mannequin man, bald, plain dark charcoal athletic shorts, soft studio lighting, '
         'plain very light blue-grey background, whole body visible')
NUM = {2: 'TWO', 3: 'THREE', 4: 'FOUR'}
POS = {2: ['TOP', 'BOTTOM'], 3: ['TOP', 'MIDDLE', 'BOTTOM'], 4: ['FIRST (top)', 'SECOND', 'THIRD', 'FOURTH (bottom)']}
import re as _re, os as _os
_HTML = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'index.html'), encoding='utf-8').read()
def _name(i):
    m = _re.search(r"""\[\s*['"]%s['"]\s*,\s*['"][a-z]+['"]\s*,\s*['"][a-z_]+['"]\s*,\s*['"][^'"]*['"]\s*,\s*['"]([^'"]*)['"]""" % i, _HTML)
    return m.group(1) if m else i
MODULES = ['redo', 'spec_01', 'spec_02', 'spec_03', 'spec_04', 'spec_05', 'spec_06']
def find(i):
    for mod in MODULES:
        S = importlib.import_module(mod).S
        if i in S: return dict(S[i], name=S[i].get('name') or _name(i))
    raise KeyError(i)
def prompt(s):
    n = len(s['frames'])
    L = [f"Fitness instruction illustration made of {NUM[n]} equal horizontal panels stacked vertically, separated by thin white gaps. "
         f"Every panel: SAME scene, SAME camera ({s['view']}), the man in EXACTLY the same spot: {STYLE}. Setting/equipment: {s['equip']}. "
         f"The {s['glow']} glow soft sky blue. Exercise: {s['name']}."]
    L += [f"{POS[n][k]} panel: {f}." for k, f in enumerate(s['frames'])]
    L.append('Technique checkpoints: ' + '; '.join(s['check']) + '.')
    if s.get('avoid'): L.append('Do NOT show: ' + '; '.join(s['avoid']) + '.')
    L.append('Exactly one man per panel, always wearing shorts. Anatomically correct. No text, no labels, no numbers, no arrows.')
    return '\n'.join(L)

def pose_prompt(s, k):
    """Single-image prompt for frame k (used for complex poses; frames are then joined with assemble.py)."""
    return '\n'.join([
        f"Fitness instruction illustration, single image. Camera: {s['view']}. {STYLE}. Setting/equipment: {s['equip']}. "
        f"The {s['glow']} glow soft sky blue. Exercise: {s['name']}.",
        f"POSE: {s['frames'][k]}.",
        'Technique checkpoints: ' + '; '.join(s['check']) + '.',
        'Do NOT show: ' + '; '.join(s.get('avoid', [])) + '.',
        'Exactly one man, wearing shorts. Anatomically correct, exactly two arms and two legs. No text, no labels, no numbers, no arrows.'])

if __name__ == '__main__':
    S = find(sys.argv[2]) if sys.argv[1] == 'any' else importlib.import_module(sys.argv[1]).S[sys.argv[2]]
    S.setdefault('name', _name(sys.argv[2]))
    print(pose_prompt(S, int(sys.argv[3])) if len(sys.argv) > 3 else prompt(S))
