"""Helpers that write a lesson's engine slides (slides.html) the same way for the K326 Chapter 2 lessons. Each lesson's L*/make_slides.py uses them."""
import html as _h
def _m(n): return 'Chapter 2 · Lesson %d' % n
def cover(n, start, alt):
    return ('<section class="slide" id="welcome" data-kind="cover" data-module="%s" data-persona-mode="investigate"><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-investigate" alt="">INVESTIGATE</span><span class="source-ref">K326 Chapter 2</span></div><div class="rd-hero"><div class="rd-hero-copy"><div class="rd-hero-kicker">Chapter 2</div><h1><span class="p5-cut">Kinematics</span></h1><div class="rd-hero-actions actions"><button class="primary" data-go="%s">Start the lesson →</button></div></div><figure class="rd-wave-art"><img data-art="cover" alt="%s"><figcaption class="rd-art-note"><span>__COVERCREDIT__</span></figcaption></figure></div><details class="identity"><summary>Name, class and saving</summary><div class="rec-profile"><label>Full name<input id="student-name" autocomplete="name"></label><label>Class<input id="student-class"></label><button id="save-profile" class="primary">Save identity</button></div><p class="save-status"></p></details></section>' % (_m(n), start, alt))
def staged(n, id_, sid, h1, src, mode='learn', pill='LEARN', kind='concept', takeaway=''):
    ta = (' data-takeaway="%s"' % _h.escape(takeaway)) if takeaway else ''
    return ('<section%s class="slide" id="%s" data-kind="%s" data-module="%s" data-persona-mode="%s" hidden=""><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-%s" alt="">%s</span><span class="source-ref">%s</span></div><h1>%s</h1><div class="rl-lab stg" id="%s"><div class="rl-fig"><p class="rl-cue"><b>LOOK AT</b><span></span></p><div class="rl-svgwrap"></div></div><div class="rl-card"></div></div></section>' % (ta, id_, kind, _m(n), mode, mode, pill, src, h1, sid))
def starter(n, h1, src, takeaway):
    return staged(n, 'm%d-starter' % n, 'st-start', h1, src, mode='solve', pill='SOLVE', kind='practice', takeaway=takeaway)
def lab(n, id_, h1, src, kick, name, desc, ph, alt):
    return ('<section class="slide" id="%s" data-kind="investigation" data-module="%s" data-persona-mode="investigate" hidden=""><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-investigate" alt="">LAB</span><span class="source-ref">%s</span></div><h1>%s</h1><div class="h10-simhost k1-soon" data-sim="%s"><div class="h10-simshot"><img data-labph="%s" alt="%s"></div><div class="h10-simcard"><p class="h10-simkick">%s</p><p class="h10-simname">%s</p><p>%s</p><p class="k1-soonpill">Coming soon</p></div><p class="k1-labcredit" data-labcr="%s"></p></div></section>' % (id_, _m(n), src, h1, id_, ph, alt, kick, name, desc, ph))
def story(n, h1, pics, beats):
    """pics: [(key, placeholder, alt)]; beats: [(kicker, big, sub_or_None, next_or_None, pic)]; the last beat holds the TALK prompt as sub and the contents button."""
    P = ''.join('<figure class="l-pic%s" data-pic="%s"><img src="%s" alt="%s"></figure>' % (' on' if i == 0 else '', k, ph, alt) for i, (k, ph, alt) in enumerate(pics))
    B = ''
    for i, (kick, big, sub, nxt, pic) in enumerate(beats):
        last = i == len(beats) - 1
        B += '<div class="l-beat" data-beat="%d"%s data-pic="%s"%s><span class="l-kicker">%s</span><p class="l-big">%s</p>' % (i, (' data-next="%s"' % nxt) if nxt else '', pic, '' if i == 0 else ' hidden', kick, big)
        if last: B += '<p class="l-talk"><b>TALK</b><span>%s</span></p><button class="primary p5-enter" data-go="sx-contents">See the contents →</button>' % sub
        elif sub: B += '<p class="l-sub">%s</p>' % sub
        B += '</div>'
    return ('<section class="slide l-story" id="mode-investigate" data-kind="section" data-module="%s" data-persona-mode="investigate" hidden=""><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-investigate" alt="">STORY</span><span class="source-ref">Lesson hook</span></div><h1>%s</h1><div class="l-story-stage"><div class="l-story-pics" title="Tap for the next part">%s<p class="l-credit">__STORYCREDIT__</p></div><div class="l-story-lines">%s</div><div class="l-story-dots" aria-hidden="true"></div></div></section>' % (_m(n), h1, P, B))
def sorter(n, id_, app, h1, src):
    return ('<section class="slide" id="%s" data-kind="practice" data-module="%s" data-persona-mode="solve" hidden=""><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-solve" alt="">SOLVE</span><span class="source-ref">%s</span></div><h1>%s</h1><div class="en-sort" id="%s"></div></section>' % (id_, _m(n), src, h1, app))
def exitq(n, ids, src):
    return ('<section class="slide" id="m%d-exit" data-kind="assessment" data-module="%s" data-persona-mode="test" hidden=""><div class="bridge"></div><div class="slide-meta"><span class="kind-pill"><img data-art="mode-test" alt="">TEST</span><span class="source-ref">%s</span></div><h1>Can you answer today\'s question now?</h1><div class="quiz paper" data-quiz="%s"><p class="l-inst">Your answers are marked after question %d.</p><div class="quiz-items"></div><div class="actions"><button class="primary quiz-submit">Mark my answers</button><button class="quiz-retry">Revise answers</button></div><p class="quiz-status" aria-live="polite"></p></div></section>' % (n, _m(n), src, ','.join(ids), len(ids)))
def write(path, parts): open(path, 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
