"""Homework page pictures for the Chapter 2 decks: up to three workbook pages side by side, with the student's blue ink taken out.
Writes build/hwprev.json: {key: {src, w, h}}. Printed page = scan page + 34 (the scan starts at printed page 35)."""
import json, base64, io, os
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); WB = '/home/claude/wb'
# key: printed pages shown (at most three, from the homework range)
SETS = {'hw-2.1A': [35, 36, 37], 'hw-2.1B': [41, 42, 43], 'hw-2.1CD': [47, 53, 54],
        'hw-2.2B1': [55, 56], 'hw-2.2B2': [57, 58],
        'hw-2.3A': [59, 60, 61], 'hw-2.3B': [65, 66, 67],
        'hw-2.3E1': [75], 'hw-2.3E2': [76],
        'hw-2.4AB': [77, 78, 83], 'hw-2.5B': [85], 'hw-MYL': [87, 88, 89]}

def clean(p):
    a = np.asarray(Image.open(os.path.join(WB, 'p-%02d.png' % (p - 34))).convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ink = (b > r + 35) & (b > g + 12)          # the student's blue pen
    halo = ink.copy()
    for dy in (-1, 0, 1):                       # and the pixels at the edge of each stroke
        for dx in (-1, 0, 1):
            halo |= np.roll(np.roll(ink, dy, 0), dx, 1)
    soft = halo & (b > r + 12)
    a[ink | soft] = 255
    return Image.fromarray(a.astype('uint8'))

out = {}
for k, pages in SETS.items():
    ims = [clean(p) for p in pages]
    h = 1100; ims = [im.resize((round(im.width * h / im.height), h), Image.LANCZOS) for im in ims]
    gap = 28; W = sum(im.width for im in ims) + gap * (len(ims) - 1)
    c = Image.new('RGB', (W, h), (255, 255, 255)); x = 0
    for im in ims: c.paste(im, (x, 0)); x += im.width + gap
    c.thumbnail((1500, 1500)); b = io.BytesIO(); c.save(b, 'WEBP', quality=72, method=6)
    out[k] = {'src': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), 'w': c.width, 'h': c.height}
    c.save(os.path.join(H, 'build', k + '.png'))
json.dump(out, open(os.path.join(H, 'build', 'hwprev.json'), 'w'))
print(len(out), 'previews', sum(len(v['src']) for v in out.values()) // 1024, 'KB')
