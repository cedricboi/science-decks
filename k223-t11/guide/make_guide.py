"""Builds the K223 Topic 11 revision guide as one offline HTML file (fonts load from jsDelivr when online)."""
import json, html, re, sys
sys.path.insert(0, '.')
from content import *

P = json.load(open('photos-small.json'))
SKY = open('sky.b64').read()
E = html.escape

def photo(key, cap, cls='ph'):
    p = P[key]
    return (f'<figure class="{cls}"><img src="{p["src"]}" width="{p["w"]}" height="{p["h"]}" alt="{E(cap)}">'
            f'<figcaption>{E(cap)}</figcaption><small class="cr">{E(p["credit"])}</small></figure>')

def mc(q, qid):
    opts = ''.join(
        f'<button type="button" class="op" data-ok="{1 if ok else 0}" data-fb="{E(fb)}">{E(t)}</button>'
        for t, ok, fb in q['opts'])
    return (f'<div class="q mcq" id="{qid}"><p class="stem">{E(q["stem"])}</p>'
            f'<div class="opts" role="group" aria-label="Choices">{opts}</div><p class="fb" aria-live="polite"></p></div>')

def wq(q, qid):
    pts = ''.join(f'<li><label><input type="checkbox" class="pt"> <span>{E(t)}</span></label></li>' for t in q['pts'])
    return (f'<div class="q wq" id="{qid}"><p class="stem">{E(q["stem"])}</p>'
            f'<textarea rows="3" placeholder="Write your answer here first."></textarea>'
            f'<button type="button" class="show">Show the model answer</button>'
            f'<div class="model" hidden><p class="ml">A model answer. Tick each point you wrote.</p><ol>{pts}</ol>'
            f'<p class="score" aria-live="polite"></p></div></div>')

def practice(qs, base):
    out = []
    for i, q in enumerate(qs):
        qid = f'{base}-q{i+1}'
        out.append(mc(q, qid) if q['t'] == 'mc' else wq(q, qid))
    return ''.join(out)

def cando(sec):
    return ('<div class="cando"><h4>Can you do these?</h4>' + ''.join(
        f'<label><input type="checkbox" class="ican" data-k="{sec["id"]}-{i}"> {E(t)}</label>' for i, t in enumerate(sec['cando'])) + '</div>')

def mistakes(ms):
    return ('<div class="watch"><h4>Watch out</h4>' + ''.join(
        f'<div class="mk"><p class="no"><span>Not this</span>{E(a)}</p><p class="yes"><span>Write this</span>{E(b)}</p></div>' for a, b in ms) + '</div>')

def cards(items):
    return '<div class="cards">' + ''.join(
        f'<article class="card">{photo(k, t, "ph sm")}<h5>{E(t)}</h5><p>{E(x)}</p></article>' for k, t, x in items) + '</div>'

def frame(f):
    return f'<div class="frame"><p class="fl">Learn this sentence. Change only the words in brackets.</p><p class="ft">{E(f)}</p></div>'


def symsvg(k):
    """One circuit symbol on a short wire, drawn the same way as in the decks (the long line of a cell is the positive terminal)."""
    I = '#15151B'
    def l(a, b, c, d, w=4): return f'<path d="M{a} {b}L{c} {d}" stroke="{I}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    x, y = 90, 45; h = {'cell': 10, 'battery': 28, 'lamp': 24, 'res': 34, 'vres': 34, 'fuse': 34, 'swo': 28, 'amm': 24, 'vol': 24, 'led': 22}[k]
    o = l(10, y, x - h, y) + l(x + h, y, 170, y)
    if k == 'cell': o += l(x - 9, y - 26, x - 9, y + 26) + l(x + 9, y - 13, x + 9, y + 13, 7) + l(x - 9, y, x + 9, y, 0)
    if k == 'battery': o += l(x - 27, y - 26, x - 27, y + 26) + l(x - 11, y - 13, x - 11, y + 13, 7) + l(x - 11, y, x + 11, y) + l(x + 11, y - 26, x + 11, y + 26) + l(x + 27, y - 13, x + 27, y + 13, 7)
    if k in ('res', 'vres', 'fuse'): o += f'<rect x="{x-34}" y="{y-12}" width="68" height="24" fill="#fff" stroke="{I}" stroke-width="4"/>'
    if k == 'vres': o += l(x - 28, y + 26, x + 26, y - 26, 3) + f'<path d="M{x+18} {y-28}L{x+28} {y-28}L{x+28} {y-18}" stroke="{I}" stroke-width="3" fill="none"/>'
    if k == 'fuse': o += l(x - 34, y, x + 34, y, 3)
    if k == 'swo': o += f'<circle cx="{x-26}" cy="{y}" r="5" fill="{I}"/><circle cx="{x+26}" cy="{y}" r="5" fill="{I}"/>' + l(x - 26, y, x + 20, y - 26)
    if k in ('lamp', 'amm', 'vol'):
        o += f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{I}" stroke-width="4"/>'
        o += (l(x - 17, y - 17, x + 17, y + 17, 3.5) + l(x + 17, y - 17, x - 17, y + 17, 3.5)) if k == 'lamp' else f'<text x="{x}" y="{y+10}" text-anchor="middle" font: font-family="Nunito Sans,Arial,sans-serif" font-weight="800" font-size="28" fill="{I}">{"A" if k == "amm" else "V"}</text>'
    if k == 'led': o += f'<path d="M{x-15} {y-17}L{x-15} {y+17}L{x+14} {y}Z" fill="#fff" stroke="{I}" stroke-width="3.5"/>' + l(x + 15, y - 17, x + 15, y + 17) + l(x - 2, y - 22, x + 12, y - 36, 3) + l(x + 11, y - 17, x + 25, y - 31, 3) + f'<path d="M{x+5} {y-37}L{x+13} {y-37}L{x+13} {y-29}M{x+18} {y-32}L{x+26} {y-32}L{x+26} {y-24}" stroke="{I}" stroke-width="3" fill="none"/>'
    return f'<svg class="sym" viewBox="0 0 180 90" role="img" aria-label="Circuit symbol">' + o.replace(' font: ', ' ') + '</svg>'

def symphoto(key, name):
    p = P[key]
    return f'<figure class="ph sm"><img src="{p["src"]}" width="{p["w"]}" height="{p["h"]}" alt="{E(name)}"><small class="cr">{E(p["credit"])}</small></figure>'

def symbols(items):
    return ('<h4>The symbols to learn</h4><div class="syms">' + ''.join(
        f'<article class="symc">{symphoto(p, n) if p else ""}{symsvg(k)}<h5>{E(n)}</h5><p>{E(t)}</p></article>' for k, n, p, t in items) + '</div>')

# ---------- sections ----------
secs = []
nav = ['<a href="#answer">How to answer</a>']
for s in SECTIONS:
    nav.append(f'<a href="#{s["id"]}">{s["num"]}</a>')
    body = []
    if s.get('points'):
        body.append('<h4>The main points</h4><ul class="pts">' + ''.join(f'<li>{p}</li>' for p in s['points']) + '</ul>')
    if s.get('factors'):
        body.append('<div class="factors">' + ''.join(f'<div class="fac"><h5>{E(a)}</h5><p>{E(b)}</p></div>' for a, b in s['factors']) + '</div>')
    if s.get('frame'):
        body.append(frame(s['frame']))
    if s.get('symbols'):
        body.append(symbols(s['symbols']))
    if s.get('photos') and s['id'] != 's5':
        body.append('<div class="phgrid">' + ''.join(photo(k, c) for k, c in s['photos']) + '</div>')
    if s.get('effects'):
        body.append('<h4>Effects of expansion and contraction</h4>' + cards(s['effects']))
    if s.get('uses'):
        body.append('<h4>Uses of expansion and contraction</h4>' + cards(s['uses']))
    if s.get('calc'):
        body.append(open(s['calc']).read())
    if s.get('groups'):
        for g, items in s['groups']:
            body.append(f'<h4>{E(g)}</h4>' + cards(items))
    if s.get('flask'):
        rows = ''.join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in s['flask'])
        body.append('<h4>The vacuum flask</h4><div class="flask">' + photo('flask', 'A vacuum flask keeps hot drinks hot and cold drinks cold.', 'ph sm') +
                    f'<table><thead><tr><th>Part</th><th>How it works</th><th>Reduces</th></tr></thead><tbody>{rows}</tbody></table></div>')
    body.append(mistakes(s['mistakes']))
    body.append('<h4>Try these</h4>' + practice(s['practice'], s['id']))
    body.append(cando(s))
    secs.append(f'<section class="sec" id="{s["id"]}"><header><span class="num">{s["num"]}</span><h2>{E(s["title"])}</h2></header>{"".join(body)}</section>')
nav.append('<a href="#mixed">Mixed test</a>')

# ---------- how to answer ----------
cmd = ''.join(f'<div class="cmd"><h5>{E(w)}</h5><p>{E(d)}</p><p class="eg"><span>Example</span>{E(q)}</p><p class="ans"><span>Answer</span>{E(a)}</p></div>' for w, d, q, a in COMMAND)
chains = ''.join(
    f'<div class="chain"><h5>{E(t)} <span class="mk2">{m}</span></h5><ol>' +
    ''.join(f'<li>{E(x)} <span class="m">[{n}]</span></li>' for x, n in pts) +
    f'</ol><p class="tip">{E(tip)}</p></div>' for t, m, pts, tip in CHAINS)
worked = ''.join(
    f'<div class="worked"><h5>{E(t)}</h5><p class="stem">{E(q)}</p><button type="button" class="show2">Show how to answer it</button>'
    f'<div class="wa" hidden><ol>' + ''.join(f'<li>{E(x)}</li>' for x in pts) + f'</ol><p class="tip">{E(tip)}</p></div></div>'
    for t, q, pts, tip in WORKED)
answer = (f'<section class="sec" id="answer"><header><span class="num">Start</span><h2>How do you answer questions in this topic?</h2></header>'
          '<h4>1. Read the command word</h4><p class="lead">The command word tells you what the examiner wants.</p>'
          f'<div class="cmds">{cmd}</div>'
          '<h4>2. Use the answer chains</h4><p class="lead">Most questions in this topic ask for one of these chains. One mark is given for each link, so write every link as a full sentence.</p>'
          f'<div class="chains">{chains}</div>'
          '<h4>3. Watch how the marks are given</h4><p class="lead">Try each question first, then open the answer.</p>'
          f'{worked}'
          '<div class="rules"><h5>Five habits that earn marks</h5><ol>'
          '<li>Draw circuit diagrams with a ruler: straight wires, square corners and the textbook symbols.</li>'
          '<li>Put the ammeter in series and the voltmeter in parallel, across the component.</li>'
          '<li>Decide first whether the components are in series or in parallel, then use the matching rule.</li>'
          '<li>For resistors in parallel, work out 1/R first, then turn it upside down to get R. Check that R is smaller than the smallest resistance.</li>'
          '<li>Write the formula first, then the numbers with their units, then the answer with its unit, which is A, V or Ω.</li></ol></div></section>')

mixed = ('<section class="sec" id="mixed"><header><span class="num">Test</span><h2>Can you answer these now?</h2></header>'
         '<p class="lead">Questions from the whole topic. Try each one before you check.</p>' + practice(MIXED, 'mx') +
         '<div class="end"><p>Well done for revising! Go back to any part where you missed a point :D</p></div></section>')

total_ican = sum(len(s['cando']) for s in SECTIONS)

page = open('template.html').read()
page = (page.replace('__SKY__', SKY).replace('__NAV__', ''.join(nav)).replace('__ANSWER__', answer)
        .replace('__SECS__', ''.join(secs)).replace('__MIXED__', mixed).replace('__TOTAL__', str(total_ican))
        .replace('__TITLE__', E(TITLE)))
open('K223-T11-Revision-Guide.html', 'w').write(page)
print('written', len(page) // 1024, 'KB')
