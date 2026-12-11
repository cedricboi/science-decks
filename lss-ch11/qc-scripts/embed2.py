# Round 3: embed the four Chapter 11 sims (11 Dec 2026).
# - one h10 block per deck, between the <!-- h10-sims --> markers, in the Heat lab look
# - the run script posts each sim's pause message when the overlay closes or the student leaves the lab slide,
#   its resume message when the sim is shown again, and removes (unloads) the iframe when the lab slide is left
# - in each Studio twin every <style>/<script> of the block gets a data-sk number and is registered in the
#   stored source (studio-src), so Save editable and Save student copy both keep every lab
import re, json, base64, io, sys
from PIL import Image

MARK = '<!-- h10-sims -->'
SIMS = '/home/claude/sims/'
CSS = open(SIMS + 'h10.css', encoding='utf-8').read()
Q = json.load(open(SIMS + 'qs.json', encoding='utf-8'))

INFO = {
 'cd': ('Change Detective', 'c1-lab-cd'),
 'ef': ('Equation Forge', 'c1-lab-ef'),
 'aa': ('Atom Accountant', 'c2-lab-aa'),
 'mb': ('Mass Balance Lab', 'c2-lab-mb'),
 'rr': ('Reaction Sorter Rush', 'c3-lab-rr'),
 'il': ('Indicator Lab', 'c5-lab-il'),
 'gr': ('Acid Test Gold Rush', 'c4-lab-gr'),
 'pr': ('pH Rescue', 'c5-lab-pr'),
 'rl': ('Reactions of Acids Lab', 'c4-lab-rl'),
 'ep': ('Electroplating Bench', 'c6-lab-ep'),
 'ch': ('Cause Hunter', 'c6-lab-ch'),
 'ru': ('Rust Race', 'c7-lab-rr'),
}
DECK = {'L1': ['cd', 'ef'], 'L2': ['aa', 'mb'], 'L3': ['rr'], 'L5': ['il', 'pr'], 'L4': ['gr', 'rl'], 'L6': ['ep', 'ch'], 'L7': ['ru']}
NEW = {'L1': [], 'L2': ['aa', 'mb'], 'L3': ['rr'], 'L5': ['il', 'pr'], 'L4': ['gr', 'rl'], 'L6': ['ep', 'ch'], 'L7': ['ru']}   # lab slides still showing "Coming soon"

def optlist(q):
    o = q.get('opts')
    if o is None: return None
    if isinstance(o, dict): return [o[k] for k in 'ABCD']
    if o and isinstance(o[0], list): return [x[1] for x in o]
    return list(o)

def correct_text(q):
    o = optlist(q); a = q.get('ans')
    if a is None or a == '': a = q.get('model')
    if isinstance(a, int): return o[a]
    raw = q.get('opts')
    if raw and isinstance(raw[0], list):
        for k, t in raw:
            if k == a: return t
    return o['ABCD'.index(a)]

def tasks(k):
    out = []
    for q in Q[k]:
        o = optlist(q)
        if o:
            out.append({"id": q['id'], "slide": INFO[k][1], "kind": "choice", "question": q['q'], "options": o,
                        "correct": correct_text(q), "model": "", "hint": "", "unit": "", "tol": None, "why": {}, "objective": "O1"})
        else:
            out.append({"id": q['id'], "slide": INFO[k][1], "kind": "written", "question": q['q'], "options": [],
                        "correct": "", "model": q.get('model') or '', "hint": "", "unit": "", "tol": None, "why": {}, "objective": "O1"})
    return out

def opts_map(keys):
    m = {}
    for k in keys:
        if k not in Q: continue
        for q in Q[k]:
            o = optlist(q)
            if o: m[q['id']] = o
    return m

def shot(k):
    im = Image.open(SIMS + k + '.png').convert('RGB'); b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6)
    return base64.b64encode(b.getvalue()).decode()

def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def host(k, blurb):
    name, slide = INFO[k]; T = tasks(k)
    dots = ''.join('<li data-q="%s">%d</li>' % (t['id'], i + 1) for i, t in enumerate(T))
    ans = ''.join('<li><b>%s</b> %s</li>' % (esc(t['question']), esc(t['correct'] or t['model'])) for t in T)
    return ('<div class="h10-simhost" data-sim="%s">'
            '<button type="button" class="h10-simshot" data-sim-open="%s" aria-label="Open %s"><img src="data:image/webp;base64,%s" alt="The opening screen of %s"><span>Tap to open</span></button>'
            '<div class="h10-simcard"><p class="h10-simkick">Open the lab</p><p class="h10-simname">%s</p><p>%s</p>'
            '<button type="button" class="h10-simgo" data-sim-open="%s">Open %s</button>'
            '<p>The questions are at the side of the lab.</p><p class="h10-simprog">Answered: <b data-sim-count>0</b> of %d</p><ol class="h10-simq">%s</ol>'
            '<details class="h10-simans"><summary>Answers</summary><ol>%s</ol></details></div></div>') % (
            k, k, name, shot(k), name, name, blurb, k, name, len(T), dots, ans)

def blob_new(k):
    return '<script type="text/plain" id="h10-sim-%s">%s</script>' % (k, base64.b64encode(open(SIMS + k + '.html', 'rb').read()).decode())

JS = r"""<script id="h10-sim-run">
/* Chapter 11 sim bridge (11 Dec 2026). Opens each lab full screen over the deck, records its answers for the Teacher Hub,
   posts the sim's pause message when the lab is closed or left and its resume message when it is shown again,
   and unloads the sim's iframe when the student leaves the lab slide (the sim keeps its own saved progress). */
(function(){var MAP={};var NAME=%NAME%;var OPTS=%OPTS%;var PMSG={cd:['hidden','visible']};
var frames={},ov=null,cur=null,D=document,run={};
function say(k,on){var f=frames[k];if(!f||!f.contentWindow||run[k]===on)return;run[k]=on;var p=PMSG[k]||['pause','resume'];try{f.contentWindow.postMessage({type:on?p[1]:p[0]},'*')}catch(e){}}
function src(k){var el=D.getElementById('h10-sim-'+k);if(!el)return '<p>This lab is missing from the file.</p>';var b=atob(el.textContent.trim()),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return new TextDecoder('utf-8').decode(u)}
function build(){ov=D.createElement('div');ov.className='h10-simov';ov.hidden=true;ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 ov.innerHTML='<div class="h10-simbar"><button type="button" class="h10-simback">← Back to the slides</button><b></b></div><div class="h10-simstage"></div>';
 D.body.appendChild(ov);ov.querySelector('.h10-simback').addEventListener('click',close)}
function unzoom(){if(!ov)return;var z=parseFloat(getComputedStyle(D.documentElement).zoom)||1;ov.style.zoom=z&&Math.abs(z-1)>.001?String(1/z):''}
addEventListener('resize',function(){if(cur)unzoom()});
function editing(){var d=D.documentElement,b=D.body;return d.classList.contains('sx-on')||b.classList.contains('sx-on')}
function open(k){if(!NAME[k])return;if(!ov)build();cur=k;ov.querySelector('b').textContent=NAME[k];var st=ov.querySelector('.h10-simstage');
 for(var x in frames){if(x!==k&&!frames[x].hidden)say(x,false);frames[x].hidden=x!==k}
 if(!frames[k]){var f=D.createElement('iframe');f.name='sim-'+k;f.title=NAME[k];f.setAttribute('allow','fullscreen; autoplay');f.setAttribute('allowfullscreen','');f.srcdoc=src(k);st.appendChild(f);frames[k]=f;run[k]=true}
 else say(k,true);
 unzoom();ov.hidden=false;D.body.classList.add('h10-simopen');setTimeout(function(){try{frames[k].focus()}catch(e){}},60)}
function close(){if(cur)say(cur,false);if(ov)ov.hidden=true;D.body.classList.remove('h10-simopen');cur=null;refresh();try{D.activeElement.blur()}catch(e){}}
function unload(k){var f=frames[k];if(!f)return;say(k,false);delete frames[k];delete run[k];f.hidden=true;setTimeout(function(){try{f.remove()}catch(e){}},250)}
function refresh(){var R=window.StudentRecords;[].forEach.call(D.querySelectorAll('.h10-simhost'),function(h){var n=0;
 [].forEach.call(h.querySelectorAll('[data-q]'),function(li){var d=false;try{d=!!(R&&R.latest(li.getAttribute('data-q')))}catch(e){}li.classList.toggle('done',d);if(d)n++});
 var c=h.querySelector('[data-sim-count]');if(c)c.textContent=String(n)})}
/* leaving the lab slide: close the lab, post its pause message and unload every sim the new slide does not open */
var last=null;
function current(){var S=D.querySelector('.stage');if(!S)return null;for(var i=0;i<S.children.length;i++){var c=S.children[i];if(c.classList&&c.classList.contains('slide')&&!c.hidden)return c}return null}
function onSlide(){var sl=current();if(!sl||sl===last)return;last=sl;var keep={};[].forEach.call(sl.querySelectorAll('[data-sim-open]'),function(b){keep[b.getAttribute('data-sim-open')]=1});
 if(cur&&!keep[cur])close();for(var k in frames)if(!keep[k])unload(k)}
function watch(){var S=D.querySelector('.stage');if(!S)return;new MutationObserver(onSlide).observe(S,{attributes:true,attributeFilter:['hidden'],subtree:true,childList:true});onSlide()}
D.addEventListener('visibilitychange',function(){if(cur)say(cur,!D.hidden)});
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-sim-open]');if(!b||editing())return;e.preventDefault();e.stopPropagation();open(b.getAttribute('data-sim-open'))},true);
window.addEventListener('keydown',function(e){if(!cur)return;if(e.key==='Escape')close();e.stopImmediatePropagation()},true);
window.addEventListener('message',function(e){var k=null;for(var x in frames)if(frames[x].contentWindow===e.source)k=x;if(!k)return;
 var d=e.data;if(!d||typeof d!=='object')return;var ty=d.type||'';if(ty!=='answer'&&ty!=='lss-sim-answer'&&ty!=='lss-sim-predict')return;
 var id=d.taskId||d.task;if(!id)return;id=MAP[id]||id;var a=d.answer!=null?d.answer:d.response;if(a==null||String(a).trim()==='')return;
 a=String(a);if(OPTS[id]&&/^[A-D]$/.test(a))a=OPTS[id]['ABCD'.indexOf(a)]||a;a=a.replace(/^[A-D]\.\s+/,'');var c=typeof d.correct==='boolean'?d.correct:null;
 try{if(window.StudentRecords)StudentRecords.answer(id,a,c,d.feedback||'')}catch(err){}refresh()});
D.addEventListener('wave-record-change',refresh);
if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',function(){refresh();watch()});else setTimeout(function(){refresh();watch()},0);
window.h10Sim={open:open,close:close,unload:unload,managed:true}})();
</script>"""

def jload(s, i):
    m = re.search(r'(<script type="application/json" id="%s"[^>]*>)(.*?)(</script>)' % i, s, re.S); return m, json.loads(m.group(2))

def run(deck, twin, fn, out):
    s = open(fn, encoding='utf-8').read()
    keys = DECK[deck]
    # 1. take out the old block and the round 2 guard (the new run script does its job)
    a = s.find(MARK + '<style id="h10-sim-style">')
    old = {}
    if a >= 0:
        b = s.find(MARK, a + 10) + len(MARK); blk = s[a:b]
        for k in re.findall(r'<script type="text/plain" id="h10-sim-(\w+)"', blk):
            old[k] = re.search(r'(<script type="text/plain" id="h10-sim-%s">.*?</script>)' % k, blk, re.S).group(1)
        s = s[:a] + s[b:]
    g = s.find('<script id="lss-sim-guard">')
    if g >= 0: s = s[:g] + s[s.find('</script>', g) + 9:]
    assert 'lss-sim-guard' not in s and 'h10-sim-run' not in s
    # 2. the new block
    name = {k: INFO[k][0] for k in keys}
    js = JS.replace('%NAME%', json.dumps(name, ensure_ascii=False)).replace('%OPTS%', json.dumps(opts_map(keys + (['cd'] if deck == 'L1' else [])), ensure_ascii=False))
    parts = ['<style id="h10-sim-style">' + CSS + '</style>']
    for k in keys:
        parts.append(old[k] if (k == 'ef') else blob_new(k))
    parts.append(js)
    # 3. lab slides
    reps = []
    if deck == 'L1':
        m = re.search(r'(<section class="slide" id="c1-lab-cd".*?<img src=")data:image/webp;base64,[^"]+(" alt="The opening screen of Change Detective">)', s, re.S)
        oldimg = s[m.end(1):m.start(2)]; reps.append((oldimg, 'data:image/webp;base64,' + shot('cd')))
    for k in NEW[deck]:
        sid = INFO[k][1]; i = s.find('<section class="slide" id="%s"' % sid); j = s.find('</section>', i)
        h0 = s.find('<div class="h10-simhost c11-soon" data-sim="%s">' % {'ru':'rr'}.get(k,k), i); assert i < h0 < j
        oldhost = s[h0:j]; blurb = re.search(r'<p class="h10-simname">[^<]*</p><p>(.*?)</p>', oldhost).group(1)
        assert oldhost.endswith('</div></div>'); reps.append((oldhost, host(k, blurb)))
    if twin:
        m0 = re.search(r'(<script type="application/json" id="studio-src"[^>]*>)(.*?)(</script>)', s, re.S)
        pre, body, post = s[:m0.start(2)], m0.group(2), s[m0.end(2):]
    else:
        pre, body, post = s, '', ''
    for o, n in reps:
        c = pre.count(o) + post.count(o); assert c == 1, ('live', o[:60], c); pre = pre.replace(o, n); post = post.replace(o, n)
    s = pre + body + post
    # 4. Hub tasks
    if NEW[deck]:
        m, T = jload(s, 'lesson-tasks'); ids = open('/home/claude/qc/r2/%s.ids' % deck).read().split()
        for k in NEW[deck]:
            sid = INFO[k][1]; si = ids.index(sid)
            pos = next((n for n, t in enumerate(T) if t['slide'] in ids and ids.index(t['slide']) > si), len(T))
            T[pos:pos] = tasks(k)
        s = s[:m.start(2)] + json.dumps(T, ensure_ascii=False) + s[m.end(2):]
    # 5. insert the block; in a twin give every element a data-sk number and register it in the stored source
    if twin:
        nmax = max(int(x) for x in re.findall(r'data-sk="(\d+)"', s))
        live, skel = [], []
        for n, p in enumerate(parts, nmax + 1):
            tag = p[:p.find('>')]; body = p[p.find('>') + 1:p.rfind('</')]; close = p[p.rfind('</'):]
            live.append(tag + ' data-sk="%d">' % n + body + close)
            skel.append(tag + ' data-sk="%d">@@SK%d@@' % (n, n) + close)
        add = MARK + ''.join(live) + MARK
        m, src = jload(s, 'studio-src')
        for o, n in reps:
            assert src.count(o) == 1, ('skeleton', o[:60]); src = src.replace(o, n)
        src = re.sub(re.escape(MARK) + '.*?' + re.escape(MARK), '', src, flags=re.S)
        e = src.rfind('</body>'); src = src[:e] + MARK + ''.join(skel) + MARK + src[e:]
        s = s[:m.start(2)] + json.dumps(src, ensure_ascii=False).replace('<', '\\u003c') + s[m.end(2):]
    else:
        add = MARK + ''.join(parts) + MARK
    e = s.rfind('</body>'); s = s[:e] + add + s[e:]
    open(out, 'w', encoding='utf-8', newline='').write(s)
    print(out, 'sims', keys, 'size', len(s))

if __name__ == '__main__':
    for deck in sys.argv[1:]:
        run(deck, False, '/home/claude/qc/r2/%s.html' % deck, '/home/claude/qc/r3/%s.html' % deck)
        run(deck, True, '/home/claude/qc/r2/%s.twin.html' % deck, '/home/claude/qc/r3/%s.twin.html' % deck)
