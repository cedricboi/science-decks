"""Builds the K223 Topic 11 revision sheet: A4 pages in the AES worksheet house style, fill in the blanks,
one part at a time on screen, with a cinematic cover and a photo banner opening each sub-chapter."""
import json, html, re, base64, io, sys
from PIL import Image
sys.path.insert(0, '.')
from sheet_content import PAGES, FINAL, BANNERS, COVER

E = html.escape
P = json.load(open('photos-small.json'))
im = Image.open('tpl/word/media/image3.png').convert('RGBA'); im.thumbnail((180, 180))
b = io.BytesIO(); im.save(b, 'PNG', optimize=True); CREST = 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

BLANK = re.compile(r'\[\[([^\]]+)\]\]')
bid = [0]
def cloze(text):
    out, last = [], 0
    for m in BLANK.finditer(text):
        out.append(E(text[last:m.start()]))
        alts = m.group(1).split('|'); bid[0] += 1
        w = max(len(a) for a in alts) + 2
        out.append(f'<input class="bl" id="b{bid[0]}" data-a="{E(json.dumps(alts))}" style="width:{w + 1}ch" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Blank {bid[0]}">')
        last = m.end()
    out.append(E(text[last:]))
    return ''.join(out)

def bank_words(page):
    ws = []
    def scan(t):
        for m in BLANK.finditer(t):
            a = m.group(1).split('|')[0]
            if not re.fullmatch(r'[\d.]+', a): ws.append(a)
    for it in page:
        if it[0] == 'cloze': [scan(t) for t in it[1]]
        if it[0] == 'calc': [scan(t) for t in it[2]]
        if it[0] == 'table': [scan(c) for r in it[2] for c in r]
    seen = []
    for w in sorted(ws, key=str.lower):
        if w.lower() not in [s.lower() for s in seen]: seen.append(w)
    return seen

def fig(key, cap, cls='fig'):
    p = P[key]
    return (f'<figure class="{cls}"><img src="{p["src"]}" alt="{E(cap)}"><figcaption>{E(cap)}</figcaption>'
            f'<small>{E(p["credit"])}</small></figure>')

qn = [0]
def wq(stem, marks, nl, pts):
    qn[0] += 1
    ans = ''.join(f'<li>{E(x)}</li>' for x in pts)
    return (f'<div class="sq"><div class="qh"><span class="qno">{qn[0]}</span><p>{E(stem)}</p></div>'
            f'<textarea class="dl" rows="{nl}" aria-label="Your answer"></textarea><div class="mk">[{marks}]</div>'
            f'<button type="button" class="reveal">Show the answer</button><div class="ma" hidden><b>Answer</b><ol>{ans}</ol></div></div>')

def mcq(stem, opts):
    qn[0] += 1
    o = ''.join(f'<button type="button" class="opt" data-ok="{1 if ok else 0}"><b>{L}</b><span>{E(t)}</span></button>' for L, t, ok in opts)
    return f'<div class="sq mc"><div class="qh"><span class="qno">{qn[0]}</span><p>{E(stem)}</p></div><div class="opts">{o}</div><p class="mfb" aria-live="polite"></p></div>'

def banner(num, title):
    key, hook = BANNERS[num]
    p = P[key]
    return (f'<div class="banner" style="--bg:url({p["src"]})"><div class="bn-in"><span class="bn-num">{num}</span>'
            f'<h2>{E(title)}</h2><p>{E(hook)}</p></div></div><small class="bn-cr2">{E(p["credit"])}</small>')

def render(item, first_of_part):
    k = item[0]
    if k == 'part':
        return banner(item[1], item[2]) if first_of_part else f'<h2 class="part"><span>{item[1]}</span>{E(item[2])}</h2>'
    if k == 'sub':
        return f'<h3 class="subh">{E(item[1])}</h3>'
    if k == 'cloze':
        return '<ul class="cloze">' + ''.join(f'<li>{cloze(t)}</li>' for t in item[1]) + '</ul>'
    if k == 'photo':
        return fig(item[1], item[2], 'fig ' + item[3])
    if k == 'figs':
        return '<div class="figs">' + ''.join(fig(a, c) for a, c in item[1]) + '</div>'
    if k == 'key':
        return f'<div class="key"><b>Learn this sentence.</b> {E(item[1])}</div>'
    if k == 'calc':
        return (f'<div class="calc"><b>Calculate.</b> {E(item[1])}<ol>' + ''.join(f'<li>{cloze(t)}</li>' for t in item[2]) + '</ol></div>')
    if k == 'table':
        head = ''.join(f'<th>{E(h)}</th>' for h in item[1])
        rows = ''.join('<tr>' + ''.join(f'<td>{cloze(c)}</td>' for c in r) + '</tr>' for r in item[2])
        return f'<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
    if k == 'draw':   # a box to draw a circuit diagram in, with the Write pen (K223 Topic 11, outcome (a))
        return f'<div class="drawbox"><b>Draw.</b> {E(item[1])}<div class="dbox" style="height:{item[2]}px" aria-label="Space to draw"></div></div>'
    if k == 'ticket':
        qs = [q for q in item[2] if q[0] == 'mc']   # open-ended questions removed (6 Dec 2026)
        if not qs: return ''
        body = ''.join(mcq(q[1], q[2]) for q in qs)
        return f'<div class="ticket"><div class="tt">Quick check {item[1]}</div>{body}</div>'
    raise ValueError(k)

# which part each page belongs to
parts, cur = [], None
for pg in PAGES:
    for it in pg:
        if it[0] == 'part': cur = it[1]; break
    parts.append(cur)
last_page_of = {p: i for i, p in enumerate(parts)}
titles = {}
for pg in PAGES:
    for it in pg:
        if it[0] == 'part' and it[1] not in titles: titles[it[1]] = it[2]

TOTAL = len(PAGES) + 1
pages, seen = [], set()
for i, pg in enumerate(PAGES):
    part = parts[i]; first = part not in seen; seen.add(part)
    bank = ''.join(f'<button type="button" class="chip">{E(w)}</button>' for w in bank_words(pg))
    head = ('<header class="school"><img src="' + CREST + '" alt="Assumption English School crest"><div><p class="s1">ASSUMPTION ENGLISH SCHOOL</p>'
            '<p class="s2">SCIENCE DEPARTMENT</p><p class="s3">Science (Physics)  •  Topic 11 Revision Sheet</p></div></header>'
            '<div class="who"><span>Name: <i></i></span><span>Class: <i class="s"></i></span><span>Date: <i class="s"></i></span></div>'
            if i == 0 else '<header class="run">Science (Physics)  •  Topic 11 Revision Sheet</header>')
    lead = ''
    if first and pg and pg[0][0] == 'part':
        lead = render(pg[0], True); pg = pg[1:]
    body = ''.join(render(it, False) for it in pg)
    check = ''
    if last_page_of[part] == i:
        check = (f'<div class="pcheck" data-part="{part}"><div><b>Finished {part}?</b><span>Check your blanks for this part before you move on.</span></div>'
                 f'<button type="button" class="pc-go">Check my blanks for {part}</button><output aria-live="polite"></output></div>')
    pages.append(f'<section class="page" id="p{i+1}" data-part="{part}"><canvas class="ink" aria-hidden="true"></canvas>{head}{lead}{body}{check}'
                 f'<footer><span>K223/T11/REV/26</span><span>Page {i+1} of {TOTAL}</span></footer></section>')

qn[0] = 0
fa = ''.join(mcq(q[1], q[2]) for q in FINAL if q[0] == 'mc')
pages.append(f'<section class="page" id="p{TOTAL}" data-part="test"><canvas class="ink" aria-hidden="true"></canvas><header class="run">Science (Physics)  •  Topic 11 Revision Sheet</header>'
             '<div class="banner slim"><div class="bn-in"><span class="bn-num">Test</span><h2>Exit ticket for the whole topic</h2><p>Can you answer these without looking back?</p></div></div>'
             '<h3 class="sec">MULTIPLE-CHOICE QUESTIONS (' + str(sum(1 for q in FINAL if q[0] == 'mc')) + ' marks)</h3><p class="instr">Tap the correct answer A, B, C or D.</p>' + fa +
             f'<p class="eop">– END OF PAPER –</p><footer><span>K223/T11/REV/26</span><span>Page {TOTAL} of {TOTAL}</span></footer></section>')

cp = P[COVER[0]]
plist = ''.join(f'<button type="button" class="cv-part" data-go="{k}"><span>{k}</span>{E(v)}<i data-score="{k}"></i></button>' for k, v in titles.items())
plist += '<button type="button" class="cv-part" data-go="test"><span>Test</span>Exit ticket for the whole topic<i></i></button>'
cover = (f'<section class="cover" id="cover" style="--bg:url({cp["src"]})"><div class="cv-in">'
         f'<img class="cv-crest" src="{CREST}" alt=""><p class="cv-k">{E(COVER[1])} · {E(COVER[3])}</p><h1>{E(COVER[2])}</h1>'
         '<p class="cv-t">Fill in the blanks to rebuild the notes, one part at a time, then check each part. Tap Write to write or highlight on the pages with your finger or Apple Pencil. Your work stays on this device.</p>'
         f'<div class="cv-parts">{plist}</div><button type="button" class="cv-start" data-go="11.1">Start with 11.1</button></div>'
         f'<small class="bn-cr">{E(cp["credit"])}</small></section>')

nav = ''.join(f'<button type="button" class="tab" data-go="{k}"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15"/><circle class="rg" cx="18" cy="18" r="15" data-ring="{k}"/></svg><span>{k}</span></button>' for k in titles)
nav += '<button type="button" class="tab" data-go="test"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15"/></svg><span>Test</span></button>'

page = (open('sheet_template.html').read().replace('__COVER__', cover).replace('__NAV__', nav)
        .replace('__PAGES__', ''.join(pages)).replace('__TITLES__', json.dumps(titles)))
open('K223-T11-Revision-Sheet.html', 'w').write(page)
print('blanks', bid[0], 'size', len(page) // 1024, 'KB')
