/* The hub round the bay: one main menu, the screens behind it, and the bar that plays the teacher. */
{
  const $ = i => document.getElementById(i), stage = $('stage'), cv = $('cv'), ctx = cv.getContext('2d'), ui = $('ui'), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const calmQ = matchMedia('(prefers-reduced-motion: reduce)'), KEY = 'bayhub4', copy = o => JSON.parse(JSON.stringify(o));
  const fresh = () => ({ ...copy(HUB.start), ans: { w113: [1] }, ink: {}, fix: {}, rev: { 1: 1, 2: 1, 5: 1 }, fresh: [], plane: 'a_plane', big: false, calm: false, av: copy(HUB.dress.START) });
  let S = fresh(), told = false, sent = 0;
  /* this page keeps nothing: the Student Hub it opens in gives the points and what the student owns, and is told of each change */
  const up = m => { if (window.parent !== window) window.parent.postMessage(m, '*'); };
  /* what the hub's server says is true: the balance, the clothes, the tickets and what each booth's next pack holds */
  const PZ = { lollipop: 'lolly', gummies: 'sweets', stickers: 'sticker', cookie: 'biscuits', chocolate: 'choco', milktea: 'boba', plushie: 'plush' }, art = k => PZ[k] || k;
  const take = (s, first) => {
    const A = S.av; A.points = s.points; A.plays = s.plays; A.dry = s.dry; A.look = s.look; A.owned = s.owned || {}; A.next = s.next || {}; A.pend = s.pend || {}; A.stickers = s.stickers || []; if (first && s.o) { A.o = s.o; sentO = JSON.stringify(s.o); }
    HUB.treats = (s.treats || []).map(t => [t.n, t.k, art(t.art), t.need || 0, t.id, t.left]); const by = {}; (s.treats || []).forEach(t => { by[t.id] = art(t.art); }); A.tickets = (s.tickets || []).map(t => ({ n: t.n, art: by[t.id] || 'sticker', code: t.code, done: t.done }));
    HUB.stick = s.stick || HUB.stick; HUB.swap = s.swap || HUB.swap; HUB.srv = { open: s.open !== false, note: s.note || '', kept: s.kept || 0, cap: s.cap || 100, board: s.board || (HUB.srv && HUB.srv.board) || null, mates: s.mates || (HUB.srv && HUB.srv.mates) || [] };
  };
  let sentO = '', wearT = 0, asked = 0; const op = (o, x) => { if (!HUB.srv) return false; if (o !== 'wear') wearNow(); up({ arc: 'op', n: ++asked, op: o, a: x === undefined ? '' : String(x) }); return true; };
  /* the outfit goes to the hub a moment after the last change, and at once before anything is spent */
  const wearNow = () => { clearTimeout(wearT); wearT = 0; const o = JSON.stringify(S.av.o); if (!HUB.srv || o === sentO) return; sentO = o; up({ arc: 'op', n: ++asked, op: 'wear', a: o }); };
  const pose = () => { const D = HUB.dress, o = copy(S.av.o); return D.ready(o, 0).then(() => { const c = document.createElement('canvas'); c.width = 300; c.height = 420; D.stand(c.getContext('2d'), o, 15, 150, 396, 62); return c.toDataURL('image/webp', .86); }).catch(() => ''); };
  /* older saves kept treats money as tokens: turn it back into points. plays = free tokens, one a game */
  if (S.av.plays === undefined) { S.av.points += (S.av.tokens || 0) * 20; delete S.av.tokens; S.av.plays = 3; }
  const token = n => { S.av.plays += n; save(); const e = document.createElement('div'); e.className = 'gift'; e.setAttribute('role', 'status'); e.innerHTML = `<img src="img/fair/token.webp" alt="">You got ${n === 1 ? 'a free token' : n + ' free tokens'}`; stage.querySelectorAll('.gift').forEach(x => x.remove()); stage.append(e); setTimeout(() => e.remove(), 3600); if (live && live.tokens) live.tokens(); };
  const save = again => { if (again) sentO = ''; if (HUB.srv && !wearT && JSON.stringify(S.av.o) !== sentO) wearT = setTimeout(wearNow, again ? 0 : 1500); if (!told || sent) return; sent = setTimeout(() => { sent = 0; up({ arc: 'save', av: copy(S.av), calm: S.calm }); }, 60); }, calm = () => calmQ.matches || S.calm, scene = new Bay();
  let zoom = 1, dpr = 1, ease = 1, clock = 0, last = 0, sig = '', slow = 0, frames = 0, nav = [], tool = '', tabY = -1, live = null;

  /* ---- pictures ---- */
  const pic = n => HUB.img[n] ? Promise.resolve() : new Promise((ok, no) => { const i = new Image(); i.onload = () => { HUB.img[n] = i; ok(); }; i.onerror = no; i.src = 'img/' + n + '.webp'; });
  const img = (n, css = '') => { const m = HUB.meta[n]; return `<img class="img" src="img/${n}.webp" alt="" width="${m.w}" height="${m.h}" style="width:auto;${css}">`; };
  const BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12H4M11 4.5L3.5 12l7.5 7.5"/></svg>';
  const top = (h, r = '', sub = '') => `<div class="top"><button class="back" data-do="back" aria-label="Back">${BACK}</button><h1>${esc(h)}</h1>${sub ? `<span class="sub">${esc(sub)}</span>` : ''}<div class="r">${r}</div></div>`;

  /* ---- the two places that draw themselves: the dressing room and the carnival ---- */
  const api = { get S() { return S; }, op, gift: () => { const e = document.createElement('div'); e.className = 'gift'; e.setAttribute('role', 'status'); e.innerHTML = '<img src="img/fair/token.webp" alt="">You got a free token'; stage.querySelectorAll('.gift').forEach(x => x.remove()); stage.append(e); setTimeout(() => e.remove(), 3600); }, bar: () => refresh(), esc, img, BACK, calm, dpr: () => dprNow() * Math.max(.7, ease), size: () => [stage.clientWidth, stage.clientHeight], save, sky(c, W, H, d) { clock += calm() ? 0 : .012; scene.t = clock; c.setTransform(d / zoom, 0, 0, d / zoom, 0, 0); scene.bay(c, 0); c.setTransform(d, 0, 0, d, 0, 0); } };
  const note = t => { const e = document.createElement('div'); e.className = 'gift'; e.setAttribute('role', 'alert'); e.textContent = t; stage.querySelectorAll('.gift').forEach(x => x.remove()); stage.append(e); setTimeout(() => e.remove(), 4200); };
  const leave = () => { if (live) live.stop(); live = null; };

  /* ---- the student's work ---- */
  const sheet = id => HUB.sheets[id], slide = id => HUB.slides[id], ans = k => S.ans[k] || (S.ans[k] = []);
  const filled = (q, a) => a !== undefined && a !== null && a !== '' && (q.t === 'ticks' ? a.ink || a.flat().every(v => v !== null) : q.t === 'match' ? a.ink || a.every(v => v !== null) : a.ink || String(a).trim() !== '');
  const left = k => sheet(k.slice(-4).replace('_', '')).q.filter((q, i) => !filled(q, ans(k)[i])).length, begun = id => sheet(id).q.some((q, i) => filled(q, ans(id)[i])), total = id => sheet(id).q.reduce((n, q) => n + q.m, 0);
  const given = () => [...new Set([...S.seen, ...S.box])], unseen = id => !S.seen.includes(id);
  /* what comes back: sums are checked against the answers, written answers count as right in this made-up copy */
  function result(id) {
    const s = sheet(id); if (!begun(id)) return s; const a = ans(id), ok = s.q.map((q, i) => q.t === 'lines' ? 1 : a[i] && a[i].ink ? 1 : +(JSON.stringify(a[i]) === JSON.stringify(q.a))), got = s.q.reduce((n, q, i) => n + (ok[i] ? q.m : 0), 0);
    return { ...s, mine: a, ok, got, note: ok.every(Boolean) ? 'Well done, all correct.' : 'Good try. Look at the one with a cross.' };
  }

  /* ---- the main menu ---- */
  function view() {
    const b = S.box.slice(0, 3), f = b[0] && slide(b[0]), n = S.hw.length;
    return {
      word: b.some(unseen) ? 'New slides' : 'Slides', line: f ? `Chap ${f[0]}: ${f[2]}` : 'Nothing new yet', box: b.map(slide),
      icons: [{ id: 'homework', l: 'Homework|allocated', say: `Homework allocated, ${n} to do`, pic: 'a_todo', n }, { id: 'file', l: 'My file', say: S.fresh.length ? `My file, ${S.fresh.length} new marks` : 'My file', pic: 'a_file', n: S.fresh.length }, { id: 'revise', l: 'Revise', pic: 'n_rev', k: .92 }, { id: 'arcade', l: 'Arcade', pic: 'a_arc' }, { id: 'me', l: 'Me', pic: 'a_me' }]
    };
  }
  function refresh() { scene.plane = S.plane; scene.still = calm(); document.body.classList.toggle('calm', S.calm); scene.v = view(); sig = ''; save(); bar(); if (scene.hz && (nav.length || calm())) paint(); }

  /* ---- opening and closing: straight away, nothing plays ---- */
  function go(to) { nav.push(to); ui.hidden = false; draw(); paint(); }
  function back() { tool = ''; leave(); nav.pop(); if (!nav.length) { clearTimeout(sent); sent = 0; wearNow(); up({ arc: 'save', av: copy(S.av), calm: S.calm }); const id = JSON.stringify(S.av.o); if (id !== pose.was) return pose().then(p => { pose.was = id; up({ arc: 'close', pic: p }); }); return up({ arc: 'close', pic: '' }); } if (nav.length) draw(); else { ui.hidden = true; ui.innerHTML = ''; } refresh(); }
  function home() { tool = ''; leave(); nav = []; ui.hidden = true; ui.innerHTML = ''; }
  function draw() { leave(); const [id, ...a] = nav[nav.length - 1]; if (HUB.screens[id]) { live = HUB.screens[id](api); ui.classList.toggle('big', !!S.big); ui.innerHTML = live.html(); live.after(ui); return; } ui.classList.toggle('big', !!S.big); ui.innerHTML = SCREENS[id](...a); after(id, a); const f = ui.querySelector('h1'); if (f) { f.tabIndex = -1; f.style.outline = 'none'; f.focus({ preventScroll: true }); } }
  const redraw = () => { if (nav.length && !live) { const y = (ui.querySelector('.desk') || {}).scrollTop || 0; draw(); const D = ui.querySelector('.desk'); if (D) D.scrollTop = y; } };

  /* ---- worksheets ---- */
  const svg = p => `<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#174FB8" stroke-width="3" stroke-linecap="round"><path d="${p}"/></svg>`, T_ = ['', svg('M4 13c2 2 4 4 5.500 6.500C12 13 16 8 21 4'), svg('M5 4c5 5 10 11 14 16M19 4C14 9 9 15 5 20')];
  function qHTML(id, q, i, mode, R, key) {
    const a = mode === 'marked' ? R.mine[i] : ans(key)[i], ro = mode !== 'work' && mode !== 'redo', bad = mode === 'marked' && !R.ok[i], show = mode === 'key' || bad && S.fix[id] !== undefined; let b = '';
    if (q.t === 'mcq') b = `<div>${q.o.map((o, k) => ro ? `<div class="opt"><i>${'ABCD'[k]}</i>${esc(o)}</div>` : `<button class="opt" data-do="mcq:${i}:${k}" aria-pressed="${a === k}"><i>${'ABCD'[k]}</i>${esc(o)}</button>`).join('')}<div class="box">( <span class="ans" id="box${i}">${a >= 0 && a !== null ? 'ABCD'[a] : ''}</span> )</div></div>`;
    if (q.t === 'lines') b = ro ? `<div class="lines" style="min-height:${q.n * 2}em">${a && a.ink ? '' : esc(a || '')}</div>` : `<textarea class="lines" data-line="${i}" aria-label="Answer to question ${i + 1}" rows="${q.n}" style="height:${q.n * 2 + .1}em">${a && a.ink ? '' : esc(a || '')}</textarea>`;
    if (q.t === 'ticks') { const g = a && !a.ink ? a : q.rows.map(() => q.cols.map(() => null)); b = `<table class="grid"><tr><td></td>${q.cols.map(c => `<th>${c}</th>`).join('')}</tr>${q.rows.map((r, y) => `<tr><th>${r}</th>${q.cols.map((c, x) => `<td><button data-do="cell:${i}:${y}:${x}" ${ro ? 'disabled' : ''} aria-label="${r}, ${c}">${g[y][x] === null ? '' : g[y][x] ? T_[1] : T_[2]}</button></td>`).join('')}</tr>`).join('')}</table>`; }
    if (q.t === 'match') b = `<div class="match" data-match="${i}">${q.l.map((l, k) => `<span>${esc(l)}<em data-l="${k}"></em></span><span><em data-r="${k}"></em>${esc(q.r[k])}</span>`).join('')}<svg aria-hidden="true"></svg></div>`;
    const model = q.t === 'mcq' ? `${'ABCD'[q.a]}  ${q.o[q.a]}` : q.t === 'lines' ? q.show : q.t === 'ticks' ? q.rows.map((r, y) => r + ': ' + q.cols.filter((c, x) => q.a[y][x]).join(' and ')).join('. ') + '.' : q.l.map((l, k) => l + ': ' + q.r[q.a[k]].toLowerCase()).join('. ') + '.';
    if (bad) b += S.fix[id] !== undefined ? `<div class="lines" style="min-height:4em;margin-top:.7em">${esc(S.fix[id])}</div>` : `<div class="fix"><textarea class="lines" id="fixbox" rows="2" style="height:4.1em" aria-label="Write a better answer" placeholder="Write a better answer here"></textarea><button class="go" data-do="sendfix:${id}">Send</button></div>`;
    if (show) b += `<p class="model">${esc(model)}</p>`;
    return `<section class="qn" id="q${i}"><b>${i + 1}</b><div><p>${esc(q.p)}</p>${b}</div><span class="mk">[${q.m}]</span>${mode === 'marked' ? `<img class="m1" src="img/${R.ok[i] ? 'yes' : 'no'}.svg" alt="${R.ok[i] ? 'Tick' : 'Cross'}">` : ''}</section>`;
  }
  const TOOL = { pen: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M4 20l1.2-5L16.6 3.6a1.7 1.7 0 0 1 2.4 0l1.4 1.4a1.7 1.7 0 0 1 0 2.4L9 18.8z"/><path d="M14.2 6l3.8 3.8"/></svg>', rub: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M9 20l-5.4-5.4a1.6 1.6 0 0 1 0-2.3l8.7-8.7a1.6 1.6 0 0 1 2.3 0l5.8 5.8a1.6 1.6 0 0 1 0 2.3L11.7 20z"/><path d="M8 8l8.4 8.4M9 20h11"/></svg>', undo: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M8.5 4L4 8.5 8.5 13"/><path d="M4.5 8.5H15a5 5 0 0 1 0 10H9"/></svg>' };
  const modeOf = (id, m) => m || (S.hw.some(h => h[0] === id) ? 'work' : S.sent.includes(id) ? 'read' : 'marked'), mark = k => { const n = left(k); return n ? `${n} left` : 'Hand in'; };
  function sheetHTML(id, m) {
    const s = sheet(id), mode = modeOf(id, m), key = mode === 'redo' || mode === 'key' ? 'r_' + id : id, R = mode === 'marked' || mode === 'read' && !begun(id) ? result(id) : null, busy = mode === 'work' || mode === 'redo', due = (S.hw.find(h => h[0] === id) || [])[1];
    const head = { work: ['Homework', '', due], read: ['Handed in', '', 'Waiting for marks'], marked: ['Marked', '<button class="score" data-do="score">Show my score</button>', ''], redo: ['Try it again', '', ''], key: ['Answers', '', ''] }[mode];
    return `<div class="scr">${top(...head)}<div class="desk ${busy || mode === 'key' ? '' : 'tall'}"><article class="paper ${tool ? 'pen' : ''}"><header><span>Assumption English School</span><span>Science</span></header><h2>Worksheet ${s.no}: ${esc(s.t)}</h2><div class="who"><span>Name: <u>Jun</u></span><span>Class: <u>2-3</u></span></div>
      ${mode === 'marked' ? `<p class="note">${esc(R.note)}</p>` : ''}${s.intro ? `<p>${esc(s.intro)}</p>` : ''}${s.fig ? `<div class="fig">${s.fig.map((f, i) => `<div><img src="img/${f}.webp" alt="${s.figL[i]}"><br>${s.figL[i]}</div>`).join('')}</div>` : ''}
      ${s.q.map((q, i) => qHTML(id, q, i, mode, R, key)).join('')}<svg class="ink" aria-hidden="true"></svg></article></div>
      ${busy ? `<div class="foot"><button class="tool" data-do="tool:pen" aria-pressed="${tool === 'pen'}" aria-label="Pen">${TOOL.pen}</button><button class="tool" data-do="tool:rub" aria-pressed="${tool === 'rub'}" aria-label="Rubber">${TOOL.rub}</button><button class="tool" data-do="undo" aria-label="Undo">${TOOL.undo}</button><div class="jump">${s.q.map((q, i) => `<button data-do="jump:${i}" class="${filled(q, ans(key)[i]) ? 'did' : ''}" aria-label="Question ${i + 1}">${i + 1}</button>`).join('')}</div>${mode === 'work' ? `<button class="go" id="hand" data-do="hand:${id}">${mark(id)}</button>` : `<button class="go" data-do="key:${id}">Show answers</button>`}</div>` : mode === 'key' ? `<div class="foot"><button class="go" style="margin-left:auto" data-do="clear:${id}">Start again</button></div>` : ''}</div>`;
  }
  const keyNow = () => { const [, id, m] = nav[nav.length - 1]; return (m === 'redo' || m === 'key' ? 'r_' : '') + id; };
  function count(k) { const b = $('hand'), id = nav[nav.length - 1][1]; if (b) b.textContent = mark(k); ui.querySelectorAll('.jump button').forEach((e, i) => e.classList.toggle('did', filled(sheet(id).q[i], ans(k)[i]))); save(); }

  /* ---- every screen ---- */
  const icon = { s: 'n_i_slide', w: 'n_i_sheet' }, statusOf = id => S.hw.some(h => h[0] === id) ? S.hw.find(h => h[0] === id)[1] : S.sent.includes(id) ? 'Handed in' : 'Marked';
  const mySheets = n => Object.keys(HUB.sheets).filter(id => sheet(id).ch === n && [...S.back, ...S.sent, ...S.hw.map(h => h[0])].includes(id)).sort((a, b) => sheet(a).no.localeCompare(sheet(b).no, 'en', { numeric: true })), mySlides = n => Object.keys(HUB.slides).filter(id => slide(id)[0] === n && given().includes(id));
  const PIC = HUB.pics;
  const SCREENS = {
    slides(id, i = 0) {
      const [ch, no, t, p] = slide(id), P = HUB.pages[id] || [[t, 'Your lesson slides open here.', [p]]], [h, sub, pics, lab] = P[i], C = HUB.chapters[ch - 1];
      return `<div class="scr full" style="--c:${C.col}">${top(`${no} ${t}`, `<span>${i + 1} of ${P.length}</span>`)}<div class="deck ${pics.length > 2 ? 'three' : ''}"><h1>${esc(h)}</h1>${sub ? `<p>${esc(sub)}</p>` : ''}<div class="pics">${pics.map((n, k) => `<figure>${img(n)}${lab ? lab[k] : ''}</figure>`).join('')}</div></div><div class="foot"><button class="go lite" data-do="page:${i - 1}" ${i ? '' : 'disabled'}>Back</button><button class="go" style="margin-left:auto" data-do="page:${i + 1}">${i + 1 < P.length ? 'Next' : 'Finish'}</button></div></div>`;
    },
    /* homework hangs on a line over the bay as plain worksheets, each with one big button. Handed in is the one other place here; marked work lives in My file */
    homework(v = 'hw') {
      const hw = v === 'hw', V = hw ? S.hw : S.sent.map(id => [id, 'Waiting for marks']), P = scene.P, n = V.length, per = hw ? (P ? (n > 2 ? 2 : max(1, n)) : (n > 4 ? 4 : max(1, n))) : min(P ? 2 : 4, max(1, n));
      const rows = []; for (let i = 0; i < n; i += per) rows.push(V.slice(i, i + per)); const m = HUB.meta.n_page, pc = (a, b) => (a / b * 100).toFixed(2) + '%', q = m.an, fit = hw || rows.length < 2 ? max(1, min(rows.length, 2)) : P ? 1.9 : 1.12;
      const soon = d => /tomorrow|today|^Was/i.test(d);
      const card = ([id, d], i) => { const s = sheet(id); return `<button class="pgc ${hw ? '' : 'p-sent'}" data-do="sheet:${id}" style="transform:rotate(${[-.7, .6, -.4, .8][i % 4]}deg)">${img('n_page')}<span class="in" style="left:${pc(q.tl[0], m.w)};right:${pc(m.w - q.tr[0], m.w)};top:${pc(q.tl[1], m.h)};bottom:${pc(m.h - q.bl[1], m.h)}"><em>Worksheet ${s.no}</em><strong>${esc(s.t)}</strong><i class="rule"></i><small class="${hw && soon(d) ? 'soon' : ''}">${d}</small><b class="go">${hw ? (begun(id) ? 'Carry on' : 'Start') : 'Open'}</b></span></button>`; };
      const sub = (k, l, c) => `<button data-do="hw:${k}" aria-pressed="${v === k}">${l}${c ? `<i class="c-${k}">${c}</i>` : ''}</button>`;
      return `<div class="scr hwk">${top(hw ? 'Homework allocated' : 'Handed in')}<div class="line v-${v} ${rows.length > 1 ? 'lots' : ''}" style="--n:${per};--r:${fit}">${rows.map(R => `<div class="rope" style="--ry:${pc(q.tl[1], m.h)}">${R.map(card).join('')}</div>`).join('') || `<div class="none"><h2>${hw ? 'All done' : 'Nothing waiting'}</h2></div>`}</div><nav class="subs" aria-label="Homework">${sub('hw', 'Homework', S.hw.length)}${sub('sent', 'Handed in', S.sent.length)}</nav></div>`;
    },
    sheet: sheetHTML,
    file(n) {
      n = +n || (S.fresh[0] ? sheet(S.fresh[0]).ch : (slide(S.box[0]) || [1])[0]); const C = HUB.chapters[n - 1], has = k => mySlides(k).length + mySheets(k).length;
      const L = [...mySlides(n).map(id => [slide(id)[1], 0, `slides:${id}`, 'n_i_slide', slide(id)[2], 'Slides']), ...mySheets(n).map(id => [sheet(id).no, 1, `sheet:${id}`, 'n_i_sheet', sheet(id).t, S.fresh.includes(id) ? '<b>New marks</b>' : 'Worksheet, ' + statusOf(id).toLowerCase().replace(/(mon|tues|wednes|thurs|fri|satur|sun)day/, d => d[0].toUpperCase() + d.slice(1))])].sort((a, b) => a[0].localeCompare(b[0], 'en', { numeric: true }) || a[1] - b[1]);
      return `<div class="scr">${top('My file')}<div class="bind" style="--c:${C.col}"><div class="pg l"><h2>Chap ${n}</h2><h1>${esc(C.t)}</h1>${img(PIC[n - 1])}</div><div class="pg r">${L.map(([no, , d, p, t, k]) => `<button class="leaf" data-do="${d}">${img(p)}<span>${no} ${esc(t)}<small>${k}</small></span></button>`).join('') || '<p class="empty">Nothing here yet</p>'}</div><div class="rings" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="tabs" id="tabs">${HUB.chapters.map(c => `<button style="--c:${c.col}" class="${has(c.n) ? '' : 'none'}" data-do="chap:${c.n}" aria-pressed="${c.n === n}">Chap ${c.n}</button>`).join('')}</div></div></div>`;
    },
    revise() {
      const has = k => mySlides(k).length + mySheets(k).length, n = Object.keys(S.rev).length;
      return `<div class="scr sea"><div class="water"></div>${top('Revise', `<span>${n} of 16 revised</span>`)}<div class="chart">${HUB.chapters.map(c => `<button data-do="rev:${c.n}" class="${has(c.n) ? '' : 'none'}" ${has(c.n) ? '' : 'disabled'}>${img(S.rev[c.n] ? 'n_b_done' : 'n_b_next')}<span><strong>Chap ${c.n}</strong>${esc(c.t)}</span></button>`).join('')}</div></div>`;
    },
    rev(n) {
      n = +n; const C = HUB.chapters[n - 1], sl = mySlides(n), ws = mySheets(n), one = (p, h, d, sub) => `<button data-do="${d}">${img(p)}<strong>${h}</strong><span>${sub}</span></button>`, back_ = ws.filter(id => S.back.includes(id));
      return `<div class="scr">${top(`Chap ${n} ${C.t}`)}<div class="pick">${sl.length ? one('n_i_slide', 'Read the slides', sl.length > 1 ? `file:${n}` : `slides:${sl[0]}`, sl.length > 1 ? sl.length + ' sets' : esc(slide(sl[0])[2])) : ''}${ws.length ? one('n_i_sheet', 'Try it again', `redo:${ws[ws.length - 1]}`, 'A clean worksheet') : ''}${back_.length ? one('a_marked', 'See my marks', `sheet:${back_[back_.length - 1]}`, esc(sheet(back_[back_.length - 1]).t)) : ''}</div><div class="end"><button class="go ${S.rev[n] ? 'lite' : ''}" data-do="done:${n}">${S.rev[n] ? 'Revised. Undo' : 'I have revised this'}</button></div></div>`;
    },
    /* two places: the carnival, and the avatar as this student has dressed it */
    arcade() { return `<div class="scr arc">${top('Arcade')}<div class="three">${[['midway', 'Carnival'], ['avatar', 'My avatar']].map(([k, l]) => `<button data-do="play:${k}"><b class="go">${l}</b></button>`).join('')}</div></div>`; },
    me() {
      const h = S.sent.length + S.back.length, all = h + S.hw.length, late = S.late, av = Math.round(S.back.reduce((s, id) => s + result(id).got / total(id), 0) / S.back.length * 100), g = given(), num = (n, l) => `<div><b>${n}</b>${l}</div>`;
      const share = n => { const s = mySlides(n), w = mySheets(n); return s.length + w.length ? (s.filter(id => !unseen(id)).length + w.filter(id => !S.hw.some(x => x[0] === id)).length) / (s.length + w.length) : 0; };
      const set = (k, l, o) => `<div class="set"><span>${l}</span><div>${o.map(([v, t]) => `<button data-do="set:${k}:${v}" aria-pressed="${String(S[k]) === v}">${t}</button>`).join('')}</div></div>`;
      return `<div class="scr">${top('Jun')}<div class="me"><section class="work"><h2>My work</h2><div class="nums">${num(`${h}<small>/${all}</small>`, 'homework handed in')}${num(`${h - late}<small>/${h}</small>`, 'on time')}${num(av + '<small>%</small>', 'average marks')}${num(`${S.seen.length}<small>/${g.length}</small>`, 'slides opened')}</div><h2>My progress</h2><div class="bars">${HUB.chapters.map(c => { const p = share(c.n), none = !(mySlides(c.n).length + mySheets(c.n).length); return `<div class="${none ? 'none' : ''}" role="img" aria-label="Chap ${c.n}, ${Math.round(p * 100)} percent done"><i><s style="height:${p * 100}%"></s></i>${c.n}</div>`; }).join('')}</div><p class="cap">How much of each chapter you have finished</p></section>
        <section class="opts"><h2>Settings</h2><div class="paints">${[['a_plane', 'Red'], ['n_plane_yel', 'Yellow'], ['n_plane_teal', 'Teal'], ['n_plane_vio', 'Violet']].map(([p, l]) => `<button data-do="paint:${p}" aria-pressed="${S.plane === p}" aria-label="${l} plane">${img(p)}</button>`).join('')}</div>${set('big', 'Words', [['false', 'Normal'], ['true', 'Bigger']])}${set('calm', 'Moving water', [['false', 'On'], ['true', 'Off']])}</section></div></div>`;
    }
  };

  /* ---- after a screen is on the page ---- */
  const dprNow = () => Math.min(window.devicePixelRatio || 1, 2);
  function after(id, a) {
if (id === 'sheet') paper(a[0], modeOf(a[0], a[1]));
    if (id === 'file') { const T = $('tabs'), b = T.querySelector('[aria-pressed=true]'); T.scrollTop = tabY >= 0 ? tabY : max(0, b.offsetTop - T.clientHeight / 2 + b.offsetHeight / 2); T.onscroll = () => { tabY = T.scrollTop; }; }
    if (id === 'arcade') Promise.all([HUB.sheet('pod'), HUB.sheet('isle'), HUB.dress.ready(S.av.o, 0)]).then(paint);
  }
  /* pencil on paper: strokes are kept as shares of the page width */
  function paper(id, mode) {
    const P = ui.querySelector('.paper'), ink = P.querySelector('.ink'), work = mode === 'work' || mode === 'redo', k = keyNow(), NS = 'http://www.w3.org/2000/svg', list = () => S.ink[k] || (S.ink[k] = []);
    const path = s => { const p = document.createElementNS(NS, 'polyline'); p.setAttribute('points', s.map(([x, y]) => x + ',' + y).join(' ')); p.setAttribute('fill', 'none'); p.setAttribute('stroke', '#174FB8'); p.setAttribute('stroke-width', '3.2'); p.setAttribute('stroke-linecap', 'round'); p.setAttribute('stroke-linejoin', 'round'); return p; };
    const show = () => { const w = P.clientWidth, h = P.clientHeight; ink.setAttribute('viewBox', `0 0 1000 ${w ? Math.round(1000 * h / w) : 1400}`); ink.replaceChildren(...list().map(path)); }; show(); P.show = show;
    ui.querySelectorAll('.lines[data-line]').forEach(t => { t.oninput = () => { if (t.scrollHeight > t.clientHeight + 4) t.style.height = t.scrollHeight + 'px'; ans(k)[+t.dataset.line] = t.value; count(k); }; });
    const M = P.querySelector('.match'); if (M) match(M, k, work, mode === 'marked' || mode === 'read' && !begun(id) ? result(id).mine : null);
    if (!work) return;
    P.addEventListener('touchstart', e => { if (e.touches[0].touchType === 'stylus' && !e.target.closest('button,textarea,.match')) e.preventDefault(); }, { passive: false });
    P.onpointerdown = e => {
      if (!(tool || e.pointerType === 'pen') || e.target.closest('.match') || !tool && e.target.closest('button,textarea')) return; e.preventDefault(); const r = P.getBoundingClientRect(), at = m => [Math.round((m.clientX - r.left) / r.width * 1000), Math.round((m.clientY - r.top) / r.width * 1000)], s = [at(e)], el = tool === 'rub' ? null : path(s); if (el) ink.append(el); try { P.setPointerCapture(e.pointerId); } catch (x) { }
      const rub = p => { const n = list().filter(q => !q.some(z => hypot(z[0] - p[0], z[1] - p[1]) < 16)); if (n.length !== list().length) { S.ink[k] = n; ink.replaceChildren(...n.map(path)); } };
      const mv = m => { const p = at(m); if (!el) return rub(p); s.push(p); el.setAttribute('points', s.map(q => q.join()).join(' ')); }; if (!el) rub(s[0]);
      const up = () => { P.removeEventListener('pointermove', mv); P.removeEventListener('pointerup', up); P.removeEventListener('pointercancel', up); if (el && s.length > 1) { list().push(s); const y = r.top + s[0][1] / 1000 * r.width, q = [...ui.querySelectorAll('.qn')].findIndex(n => { const b = n.getBoundingClientRect(); return y >= b.top && y <= b.bottom; }); if (q >= 0 && !filled(sheet(id).q[q], ans(k)[q])) ans(k)[q] = { ink: 1 }; } count(k); };
      P.addEventListener('pointermove', mv); P.addEventListener('pointerup', up); P.addEventListener('pointercancel', up);
    };
  }
  function match(M, key, work, mine) {
    const i = +M.dataset.match, g = M.querySelector('svg'), get = () => { const a = mine ? mine[i] : ans(key)[i]; return a && !a.ink ? a : [null, null, null]; }, c = (s, k) => { const e = M.querySelector(`[data-${s}="${k}"]`).getBoundingClientRect(), b = M.getBoundingClientRect(); return [e.left + e.width / 2 - b.left, e.top + e.height / 2 - b.top]; };
    const line = (a, b) => `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="#174FB8" stroke-width="4" stroke-linecap="round"/>`, show = x => { g.innerHTML = get().map((r, l) => r === null ? '' : line(c('l', l), c('r', r))).join('') + (typeof x === 'string' ? x : ''); }; show(); M.show = show; if (!work) return; let armed = null;
    const near = e => { let best = null, d = 1e9; for (const s of ['l', 'r']) for (let k = 0; k < 3; k++) { const p = c(s, k), b = M.getBoundingClientRect(), q = hypot(e.clientX - b.left - p[0], e.clientY - b.top - p[1]); if (q < d) { d = q; best = [s, k]; } } return d < max(46, M.clientWidth * .14) ? best : null; };
    const join = (p, q) => { if (!p || !q || p[0] === q[0]) return false; const [l, r] = p[0] === 'l' ? [p[1], q[1]] : [q[1], p[1]], a = [...get()]; a.forEach((v, k) => { if (v === r) a[k] = null; }); a[l] = r; ans(key)[i] = a; count(key); return true; };
    M.onpointerdown = e => { e.preventDefault(); e.stopPropagation(); const s = near(e); if (!s) return; if (armed && join(armed, s)) { armed = null; show(); return; } const b = M.getBoundingClientRect(), mv = m => show(line(c(...s), [m.clientX - b.left, m.clientY - b.top])), up = m => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); armed = join(s, near(m)) ? null : s; show(); }; addEventListener('pointermove', mv); addEventListener('pointerup', up); addEventListener('pointercancel', up); };
  }

  /* ---- every press ---- */
  function act(d) {
    const [k, a, b, c] = d.split(':'), cur = nav[nav.length - 1] || [], id = cur[1], key = cur[0] === 'sheet' ? keyNow() : '';
    const DO = {
      back, slides: () => { open_(a); }, sheet: () => { S.fresh = S.fresh.filter(id => id !== a); go(['sheet', a]); }, redo: () => go(['sheet', a, 'redo']), key: () => { cur[2] = 'key'; tool = ''; redraw(); }, clear: () => { S.ans['r_' + a] = []; S.ink['r_' + a] = []; cur[2] = 'redo'; draw(); save(); },
      page: () => { const n = (HUB.pages[id] || [1]).length; if (+a >= n) back(); else { cur[2] = +a; draw(); } },
      file: () => { tabY = -1; go(['file', a]); }, chap: () => { cur[1] = a; draw(); }, hw: () => { cur[1] = a; draw(); }, play: () => a === 'homework' ? up({ arc: 'homework' }) : go([a]), rev: () => go(['rev', a]), done: () => { if (S.rev[a]) delete S.rev[a]; else S.rev[a] = 1; save(); if (S.rev[a]) back(); else draw(); },
      mcq: () => { ans(key)[+a] = +b; $('box' + a).textContent = 'ABCD'[b]; ui.querySelectorAll(`#q${a} .opt`).forEach((e, i) => e.setAttribute('aria-pressed', i === +b)); count(key); },
      cell: () => { const q = sheet(id).q[+a]; let g = ans(key)[+a]; if (!g || g.ink) g = ans(key)[+a] = q.rows.map(() => q.cols.map(() => null)); const v = g[+b][+c]; g[+b][+c] = v === null ? 1 : v ? 0 : null; ui.querySelector(`[data-do="${d}"]`).innerHTML = g[+b][+c] === null ? '' : g[+b][+c] ? T_[1] : T_[2]; count(key); },
      tool: () => { tool = tool === a ? '' : a; ui.querySelector('.paper').classList.toggle('pen', !!tool); ui.querySelectorAll('.tool[aria-pressed]').forEach(e => e.setAttribute('aria-pressed', e.dataset.do === 'tool:' + tool)); },
      undo: () => { (S.ink[key] || []).pop(); ui.querySelector('.paper').show(); save(); }, jump: () => { ui.querySelector('.desk').scrollTo({ top: $('q' + a).offsetTop - 20 }); },
      hand: () => { const n = sheet(a).q.findIndex((q, i) => !filled(q, ans(a)[i])); if (n >= 0) { act('jump:' + n); return; } S.hw = S.hw.filter(h => h[0] !== a); S.sent.unshift(a); back(); if (!nav.length) go(['homework']); token(1); },
      score: () => { const e = ui.querySelector('.score'), R = result(id); e.textContent = e.textContent === 'Show my score' ? `${R.got} / ${total(id)}` : 'Show my score'; },
      sendfix: () => { const v = $('fixbox').value.trim(); if (!v) { $('fixbox').focus(); return; } S.fix[a] = v; save(); redraw(); },
      paint: () => { S.plane = a; refresh(); draw(); }, set: () => { S[a] = b === 'true'; refresh(); draw(); }
    };
    if (DO[k]) DO[k]();
  }
  function open_(id) { if (unseen(id)) S.seen.push(id); save(); go(['slides', id, 0]); }

  /* ---- the bar: you are the teacher ---- */
  function bar() {
    const b = (d, l, off) => `<button type="button" data-bar="${d}" ${off ? 'disabled' : ''}>${l}</button>`, s = HUB.nextSlides.find(i => !given().includes(i)), h = HUB.nextHw.find(([i]) => !S.hw.some(x => x[0] === i) && !S.sent.includes(i) && !S.back.includes(i));
    $('bar').innerHTML = b('slides', 'Give slides', !s) + b('hw', 'Give homework', !h) + b('mark', 'Return marked work', !S.sent.length) + b('token', 'Give a token') + b('owe', `You owe ${HUB.owed(S.av)}`) + '<span class="gap"></span>' + b('again', 'Start again') + b('hide', 'Hide bar');
  }
  function press(d) {
    if (d === 'hide') { $('bar').hidden = true; $('show').hidden = false; return; }
    if (d === 'slides') { const s = HUB.nextSlides.find(i => !given().includes(i)); if (s) S.box.unshift(s); S.box = S.box.slice(0, 3); home(); }
    if (d === 'hw') { const h = HUB.nextHw.find(([i]) => !S.hw.some(x => x[0] === i) && !S.sent.includes(i) && !S.back.includes(i)); if (h) S.hw.push(h); }
    if (d === 'mark' && S.sent.length) { const id = S.sent.pop(); S.back.unshift(id); S.fresh.unshift(id); }
    if (d === 'owe') { if (!nav.length || nav[nav.length - 1][0] !== 'owe') go(['owe']); return; }
    if (d === 'token') { token(1); return; }
    if (d === 'again') { S = fresh(); home(); }
    refresh(); redraw();
  }
  $('bar').onclick = e => { const b = e.target.closest('[data-bar]'); if (b && !b.disabled) press(b.dataset.bar); };
  $('show').onclick = () => { $('bar').hidden = false; $('show').hidden = true; };
  ui.onclick = e => { const b = e.target.closest('[data-do]'); if (b && !b.disabled && b.dataset.do) act(b.dataset.do); };
  function tap(id) { scene.hover = null; if (id.startsWith('slide-')) open_(S.box[+id.slice(6)]); else { tabY = -1; go([id]); } }
  $('hits').onclick = e => { const b = e.target.closest('button'); if (b) tap(b.dataset.id); };
  $('hits').onpointerover = e => { if (e.pointerType === 'mouse') { const b = e.target.closest('button'); scene.hover = b ? b.dataset.id : null; } }; $('hits').onpointerleave = () => { scene.hover = null; };
  addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input,textarea')) return; if (e.key === 'Escape' && nav.length) { if (live && live.esc && live.esc()) return; back(); } const c = nav[nav.length - 1]; if (c && c[0] === 'slides') { if (e.key === 'ArrowRight') act('page:' + (c[2] + 1)); if (e.key === 'ArrowLeft' && c[2]) act('page:' + (c[2] - 1)); } });

  /* ---- drawing ---- */
  function size() {
    const W = stage.clientWidth, H = stage.clientHeight; if (!W || !H) return; dpr = Math.min(dprNow() * ease, Math.sqrt(7e6 / (W * H))); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); zoom = Math.max(1, 700 / Math.min(W, H));
    stage.style.setProperty('--m', Math.min(W, H) / 100 + 'px'); stage.classList.toggle('port', H > W); stage.style.setProperty('--w', W / 100 + 'px'); stage.style.setProperty('--h', H / 100 + 'px'); const turned = scene.P !== undefined && scene.P !== H > W; scene.size(W * zoom, H * zoom); sig = ''; if (live) live.size(W, H); if (turned && nav.length && ['homework', 'arcade'].includes(nav[nav.length - 1][0])) draw(); if (scene.v) paint();
    const P = ui.querySelector('.paper'); if (P && P.show) { P.show(); const M = P.querySelector('.match'); if (M && M.show) M.show(); }
  }
  function taps() {
    const list = nav.length ? [] : scene.hits(), s = list.map(h => h.id + h.say).join() + scene.W; if (s === sig) return; sig = s;
    $('hits').replaceChildren(...list.map(h => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', h.say); b.dataset.id = h.id; Object.assign(b.style, { left: h.x / zoom + 'px', top: h.y / zoom + 'px', width: h.w / zoom + 'px', height: h.h / zoom + 'px' }); return b; }));
  }
  function paint() { ctx.setTransform(dpr / zoom, 0, 0, dpr / zoom, 0, 0); ctx.globalAlpha = 1; scene.t = clock; const o = nav.length && nav[nav.length - 1][0]; if (!o) scene.draw(ctx); else if (o === 'homework') scene.deck(ctx); else if (o === 'arcade') scene.arcade(ctx, S.av.o); else if (live) ctx.clearRect(0, 0, scene.W, scene.H); else scene.inner(ctx); taps(); }
  function tick(now) {
    requestAnimationFrame(tick); const gap = now - last; last = now; if (!scene.v) return; const dt = Math.min(.05, gap / 1000);
    if (nav.length || calm()) return;   // an open screen is still, so nothing is redrawn
    clock += dt; paint(); if (gap < 200) { frames++; if (gap > 27) slow++; if (frames === 90) { if (slow > 45 && ease > .6) { ease *= .8; size(); } frames = slow = 0; } }
  }
  const FIRST = ['a_plate', 'a_board', 'a_frond', 'a_cloud0', 'a_cloud1', 'a_cloud2', 'a_plane', 'a_arc'];
  let map = 0; async function begin(m) {
    HUB.srv = null; asked = 0; if (m.srv) { S.av = Object.assign(copy(HUB.dress.START), { best: m.best || {}, tickets: [] }); take(m.srv, true); m.points = undefined; } else if (m.av && m.av.o && m.av.owned) S.av = Object.assign(copy(HUB.dress.START), m.av); if (typeof m.points === 'number') S.av.points = m.points; S.calm = !!m.calm; pose.was = m.pic ? JSON.stringify(S.av.o) : ''; told = true;
    try { await Promise.all((m.tab === 'midway' ? ['a_plate'] : FIRST).map(pic).concat(['HubBay', 'HubBayText'].map(f => document.fonts ? document.fonts.load('40px ' + f).catch(() => 0) : 0))); } catch (e) { $('wait').textContent = 'The pictures did not load. Go back and open it again.'; return; }
    $('wait').hidden = true; document.body.classList.toggle('calm', S.calm); size(); go([m.tab === 'midway' ? 'midway' : 'avatar']); if (!map) { map = 1; new ResizeObserver(size).observe(stage); }
  }
  addEventListener('message', e => { if (e.source === parent && e.data && e.data.arc === 'open') { leave(); nav = []; begin(e.data); } });
  addEventListener('message', e => {
    const m = e.data; if (e.source !== parent || !m || m.arc !== 'state' || !HUB.srv) return; if (m.srv && m.n < asked) m.srv = null; if (m.srv) take(m.srv); if (m.err) note(m.err); if (live && live.state) live.state(m);
  });
  up({ arc: 'ready' });
  requestAnimationFrame(t => { last = t; tick(t); });
  HUB.test = { act, press, tap, get S() { return S; }, scene, get live() { return live; } };
}
