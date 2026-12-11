"""Take the blur out of the ten slide-entrance keyframes (the WebKit crash found in the T8 QC, 10 Dec 2026). Usage: python3 fix_blur.py FILE..."""
import re, sys
NAMES = ['nl-rise', 'nl-bloom', 'sx-rise', 'sx-bloom', 'sxl-rise', 'sxl-bloom', 'sxtoc-in', 'fxSlam', 'fxArt', 'c1sCh']
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read(); n = 0
    def fix(m):
        global n
        t = re.sub(r';?filter:(blur\([\d.]+px\)|none)', '', m.group(0)); n += t != m.group(0); return t.replace('{;', '{')
    s = re.sub(r'@keyframes\s+(?:%s)\s*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}' % '|'.join(map(re.escape, NAMES)), fix, s)
    open(f, 'w', encoding='utf-8').write(s); print(f, n, 'keyframes fixed', 'blur left:', len(re.findall(r'@keyframes\s+(?:%s)\s*\{[^@]*?blur' % '|'.join(NAMES), s)))
