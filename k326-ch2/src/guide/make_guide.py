"""Builds the K326 Chapter 2 Kinematics revision guide as one offline HTML file (fonts load from jsDelivr when online)."""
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
    if s.get('photos') and s['id'] != 's5':
        body.append('<div class="phgrid">' + ''.join(photo(k, c) for k, c in s['photos']) + '</div>')
    if s.get('effects'):
        body.append('<h4>Effects of expansion and contraction</h4>' + cards(s['effects']))
    if s.get('uses'):
        body.append('<h4>Uses of expansion and contraction</h4>' + cards(s['uses']))
    if s['id'] == CALC_IN:
        body.append(open('calc.html').read())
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
          '<li>Name the region in full: "infrared radiation", not "infra" or "heat rays".</li>'
          '<li>Give both parts of a comparison: "X-rays have a higher frequency than microwaves".</li>'
          '<li>Link the use to the property: "gamma rays pass through the pack and kill bacteria".</li>'
          '<li>Name the effect when you describe harm: heating effect or ionising effect.</li>'
          '<li>Write a number with its unit, such as 3.0 × 10⁸ m/s or 3.26 m.</li></ol></div></section>')

mixed = ('<section class="sec" id="mixed"><header><span class="num">Test</span><h2>Can you answer these now?</h2></header>'
         '<p class="lead">Questions from the whole topic. Try each one before you check.</p>' + practice(MIXED, 'mx') +
         '<div class="end"><p>Well done for revising! Go back to any part where you missed a point :D</p></div></section>')

total_ican = sum(len(s['cando']) for s in SECTIONS)

page = open('template.html').read()
page = (page.replace('__SKY__', SKY).replace('__NAV__', ''.join(nav)).replace('__ANSWER__', answer)
        .replace('__SECS__', ''.join(secs)).replace('__MIXED__', mixed).replace('__TOTAL__', str(total_ican))
        .replace('__TITLE__', E(TITLE)))
open('K326 Ch2 Revision Guide.html', 'w').write(page)
print('written', len(page) // 1024, 'KB')
