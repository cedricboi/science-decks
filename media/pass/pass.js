/* The flight passport. It opens over the Student Hub, is given what the server keeps (host sends {pass:'state'}), and asks for
   one thing at a time. It keeps nothing itself. */
(() => {
const $ = s => document.querySelector(s), still = matchMedia('(prefers-reduced-motion:reduce)'); let calm = false; const quiet = () => still.matches || calm;
const esc = s => String(s === undefined || s === null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const NUM = ['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty', 'Twenty-one'], num = n => NUM[n] || String(n);
const RANK = [
  { n: 'Crew', ink: '#1F5E9E', say: '#07365F', rim: 'linear-gradient(135deg,#fff,#9CB6CC 40%,#fff 60%,#7F9DB6)', msg: () => 'Everyone starts here. Good to have you.' },
  { n: 'Navigator', ink: '#0A6E73', say: '#07365F', rim: 'linear-gradient(135deg,#C9FFF4,#17A79B 40%,#E6FFFA 60%,#0B7F80)', msg: n => `${n} stamps already. You got started, and that takes effort.` },
  { n: 'Co-pilot', ink: '#4A22A8', say: '#ffffff', rim: 'linear-gradient(135deg,#E9DBFF,#7A4BE0 40%,#F6C9FF 60%,#5A2BC4)', msg: n => `${n} stamps. You keep coming back to the work, and it adds up.` },
  { n: 'Captain', ink: '#A3261A', say: '#07365F', rim: 'linear-gradient(135deg,#FFF3C4,#E8A50E 40%,#FFFBE6 60%,#B87400)', msg: n => `${n} stamps. You did the work, even in the hard chapters.` },
  { n: 'Commander', ink: '#0B1258', say: '#ffffff', rim: 'linear-gradient(135deg,#FF9BD2,#FFD66B 25%,#7DF0C0 50%,#74B4FF 72%,#D093FF)', msg: n => `${n} stamps. You stuck with it, chapter after chapter.` }];
const HATS = [{}, { hat: 'hat_cap' }, { hat: 'hat_pilot' }, { hat: 'hat_captain' }, { hat: 'hat_captain', top: 'top_captain', back: 'back_cape' }];
const INK = ['#B3261E', '#1C4FA0', '#0B6B4B', '#7A2E8E'], TURN = [-8, 6, 5, -6, 7, -5, -7, 8];
const WORDS = ['I get my work in.', 'I fix my mistakes.', 'I keep trying.', "I ask when I'm stuck.", 'I help my friends learn.', "I'm getting better at this."];
const ORD = { 2: 'Second', 3: 'Third', 4: 'Fourth', 5: 'Fifth' };
/* what it says when a stamp lands: what the student did, never how clever they are */
const SAY = [
  c => c.has[4] ? `Ch ${c.num} is in. Late still counts, and you did it.` : [`Ch ${c.num} is in. You got it done.`, `You handed in Ch ${c.num}. That's one more finished.`, `Ch ${c.num} is in. You're keeping it up.`][c.num % 3 || 0],
  c => c.has[2] && c.has[3] === c.has[2] ? [`You went back and fixed Ch ${c.num}. That takes patience.`, `You looked at your mistakes in Ch ${c.num}, and you fixed them.`, `Ch ${c.num} corrections are done. You know it better now.`][c.num % 3 || 0] : `Ch ${c.num} corrections are done.`,
  c => c.t > 1 ? `${ORD[c.t] || num(c.t) + ' tries. That last'} try, and you got Ch ${c.num}. You didn't give up.` : [`You got Ch ${c.num}. Your practice worked.`, `You got Ch ${c.num}. You put the work in.`][c.num % 2 || 0]];
let D = null, at = 0, busy = false, fresh = null, pageBg = 0, rk = 0, Q = null, sent = '';
const up = m => parent.postMessage(m, '*'), op = (o, a) => up({ pass: 'op', op: o, a: a === undefined ? '' : a });
const cnt = f => D.ch.reduce((t, c) => t + [...c.s].filter(f).length, 0), landed = () => cnt(x => x === '2'), rankOf = n => D.at.reduce((a, v, i) => n >= v ? i : a, 0), label = c => c.num ? 'Ch ' + c.num : c.n;

/* ---------- the student's own avatar, in the hat of the rank ---------- */
const im = {}, FIG = {}, load = n => im[n] ? im[n].p : (im[n] = {}, im[n].p = new Promise(ok => { const i = new Image(); i.onload = () => { im[n].i = i; ok(); }; i.onerror = () => ok(); i.src = 'av/' + n + '.webp'; }));
const cvs = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.ceil(w)); c.height = Math.max(1, Math.ceil(h)); return c; };
const fig = (r, pose) => FIG[r + pose] || (FIG[r + pose] = drawFig(r, pose));
async function drawFig(r, pose) {
  const o = { ...D.o, ...HATS[r] }, T = HUB.dress, L = T.layers(o, 0).filter(l => PAV[l[0]] && !l[0].startsWith('pet_')); await Promise.all(L.map(l => load(l[0])));
  const B = L.map(([n, col]) => ({ r: PAV[n][pose], i: im[n].i, col: col && T.tint(n.replace('_u', '')) ? col : '' })).filter(b => b.r && b.i); if (!B.length) return '';
  const q = 1.6, e = 4, x0 = Math.min(...B.map(b => -b.r[4])), y0 = Math.min(...B.map(b => -b.r[5])), x1 = Math.max(...B.map(b => b.r[2] - b.r[4])), y1 = Math.max(...B.map(b => b.r[3] - b.r[5])), c = cvs((x1 - x0) * q + e * 2 + 4, (y1 - y0) * q + e * 2 + 4), g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high';
  for (const { r: a, i, col } of B) { let s = i, sx = a[0], sy = a[1]; if (col) { s = cvs(a[2], a[3]); const t = s.getContext('2d', { willReadFrequently: true }); t.drawImage(i, a[0], a[1], a[2], a[3], 0, 0, a[2], a[3]); t.globalCompositeOperation = 'multiply'; t.fillStyle = col; t.fillRect(0, 0, a[2], a[3]); t.globalCompositeOperation = 'destination-in'; t.drawImage(i, a[0], a[1], a[2], a[3], 0, 0, a[2], a[3]); sx = sy = 0; } g.drawImage(s, sx, sy, a[2], a[3], (-a[4] - x0) * q + e + 2, (-a[5] - y0) * q + e + 2, a[2] * q, a[3] * q); }
  const k = cvs(c.width, c.height), t = k.getContext('2d', { willReadFrequently: true }); t.drawImage(c, 0, 0); t.globalCompositeOperation = 'source-in'; t.fillStyle = '#0B1230'; t.fillRect(0, 0, k.width, k.height);
  const z = cvs(c.width, c.height), w = z.getContext('2d', { willReadFrequently: true }); for (let a = 0; a < 8; a++) w.drawImage(k, Math.cos(a * PI / 4) * e, Math.sin(a * PI / 4) * e); w.globalCompositeOperation = 'destination-out'; for (let a = 0; a < 4; a++) w.drawImage(c, 0, 0); w.globalCompositeOperation = 'source-over'; w.drawImage(c, 0, 0);
  return new Promise(ok => z.toBlob(b => ok(b ? URL.createObjectURL(b) : z.toDataURL()), 'image/png'));
}
const put = (sel, r, pose) => { const i = $(sel); if (i) fig(r, pose).then(u => { if (u && i.isConnected) i.src = u; }); };

/* ---------- the pages ---------- */
const pts = (x, y, r) => { let d = ''; for (let i = 0; i < 10; i++) { const a = -PI / 2 + i * PI / 5, q = i % 2 ? r * .44 : r; d += (i ? 'L' : 'M') + (x + q * cos(a)).toFixed(1) + ' ' + (y + q * sin(a)).toFixed(1); } return d + 'Z'; };
function route(n) {
  const T = D.all, X = v => 20 + v / T * 360, Y = v => 40 - sin(v / T * PI * .6) * 22, P = m => { let p = ''; for (let v = 0; v <= m; v += .5) p += (v ? 'L' : 'M') + X(v).toFixed(1) + ' ' + Y(v).toFixed(1); return p; };
  return `<svg class="a route" viewBox="0 0 400 62" aria-hidden="true"><path d="${P(T)}" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/><path d="${P(n)}" fill="none" stroke="#FFC21F" stroke-width="5" stroke-linecap="round"/>${D.at.map(v => `<circle cx="${X(v)}" cy="${Y(v)}" r="8" fill="${n >= v ? '#FFC21F' : '#ffffff55'}" stroke="#fff" stroke-width="3"/>`).join('')}<image href="img/plane.webp" x="${X(n) - 42}" y="${Y(n) - 42}" width="88" height="45"/></svg>`;
}
function cover() {
  const R = RANK[rk], C = $('#cover'), nm = D.first; C.style.cssText = `--ink:${R.ink};--rim:${R.rim}`;
  C.innerHTML = `<span class="a sc" style="background-image:url(img/s${rk}.webp)"><span class="a ray"></span></span><img class="a dock" src="img/board.webp" alt=""><img class="a av" alt=""><img class="a bdg" src="img/b${rk}.webp" alt=""><span class="a rk">${R.n}</span><span class="a own">\u201c${WORDS[D.own]}\u201d</span><span class="a low"></span><span class="a nm" style="font-size:${Math.min(14, 72 / Math.max(5, nm.length)).toFixed(1)}cqw">${esc(nm)}</span><span class="a cls">Flight pass<br>${esc(D.cls)} 2027</span>${route(landed())}${D.line && !D.read ? '<button class="a mail" aria-label="Read the line from Mr Cedric"><img src="img/mail.webp" alt="">For you</button>' : ''}<span class="a sheen"></span><span class="a edge"></span>`;
  put('#cover .av', rk, 'win'); const m = $('#cover .mail'); if (m) m.onclick = e => { e.stopPropagation(); turn(2); };
}
function stamp(c, i) {
  const s = c.s, f = fresh && fresh.c === c ? fresh.k : -1, has = j => s[j] === '2' || f === j, o = j => (has(j) ? '' : 'no ') + (f === j ? 'land' : ''), k = /^science:(9|1[0-6])$/.test(c.k) ? 'k' + c.num : 'kx', nm = c.n.length > 24 ? c.n.slice(0, 23) + '\u2026' : c.n;
  return `<button class="stamp" data-c="${i}" aria-label="${esc(label(c) + ', ' + c.n)}, ${[0, 1, 2].filter(has).length} of 3 stamps" style="--r:${TURN[i % 8]}deg;--c:${INK[i % 4]};--k:url(img/${k}.webp)"><svg viewBox="0 0 120 120"><defs><path id="t${i}" d="M60 60 m-43 0 a43 43 0 1 1 86 0"/></defs><g class="${o(0)}" style="transform-origin:60px 60px"><circle cx="60" cy="60" r="57" fill="none" stroke="currentColor" stroke-width="4"/><circle cx="60" cy="60" r="37" fill="none" stroke="currentColor" stroke-width="2" stroke-dasharray="4 3"/><text font-family="HubBay" font-size="${nm.length > 20 ? 9.5 : nm.length > 16 ? 11.5 : 13}" fill="currentColor" text-anchor="middle"><textPath href="#t${i}" startOffset="50%">${esc(nm)}</textPath></text><text x="60" y="110" font-family="HubBay" font-size="11" fill="currentColor" text-anchor="middle">${esc(c.num ? 'Ch ' + c.num : '')}</text></g><path class="star ${o(2)}" d="${pts(101, 97, 21)}" fill="${has(2) ? '#FFB400' : '#FFFDF6'}" stroke="${has(2) ? '#FFFDF6' : 'currentColor'}" stroke-width="3" stroke-linejoin="round"/></svg><span class="k ${o(1)}"></span>${f >= 0 ? '<img class="tool" src="img/stamper.webp" alt="">' : c.q && s[2] === '0' ? '<span class="todo">Try the check</span>' : ''}</button>`;
}
const grid = (L, from) => { const n = Math.ceil(Math.max(4, D.ch.length / 2) / 2); return `<div class="gr" style="grid-template-rows:repeat(${n},1fr)">${L.map((c, i) => stamp(c, i + from)).join('')}</div>`; };
function pages() {
  const h = Math.max(4, Math.ceil(D.ch.length / 2)); $('#p1').innerHTML = grid(D.ch.slice(0, h), 0); $('#p2').innerHTML = grid(D.ch.slice(h), h);
  document.querySelectorAll('.stamp').forEach(b => b.onclick = e => { e.stopPropagation(); if (!busy) chap(D.ch[+b.dataset.c]); });
  $('#p3').innerHTML = `<div class="in"><h2>My line</h2><p>Tap the one that's true for you. It goes on your cover.</p><div class="pick">${WORDS.map((w, i) => `<button data-i="${i}" aria-pressed="${i === D.own}">${w}</button>`).join('')}</div><div class="got">${RANK.map((q, i) => `<span class="${i > rk ? 'off' : ''}"><img src="img/b${i}.webp" alt="">${q.n}</span>`).join('')}</div></div>`;
  $('#p3').querySelectorAll('[data-i]').forEach(b => b.onclick = e => { e.stopPropagation(); D.own = +b.dataset.i; op('own', D.own); pages(); cover(); tell(['You get your work in.', 'You fix your mistakes.', 'You keep trying.', "You ask when you're stuck.", 'You help your friends learn.', "You're getting better at this."][D.own]); });
  $('#p4').innerHTML = `<div class="in"><h2>A line from Mr Cedric</h2>${D.line ? `<p class="hand">${esc(D.line)}</p>` : `<p style="flex:1">When he writes to you, it shows here.</p>`}<div class="sig"><span>${D.line ? 'Mr Cedric' : ''}</span><img src="img/mail.webp" alt=""></div></div>`;
  reach();
}
/* only the pages you can see can be pressed or read out */
function reach() { const on = { cover: at === 0, p1: at === 1, p2: at === 1, p3: at === 2, p4: at === 2 }; for (const k in on) { const e = $('#' + k); if (on[k]) e.removeAttribute('inert'); else e.setAttribute('inert', ''); } }
function world(r) { const a = $('#g' + pageBg), b = $('#g' + (pageBg ^= 1)); b.style.backgroundImage = `url(img/s${r}.webp)`; b.classList.add('on'); a.classList.remove('on'); document.body.dataset.r = r; document.body.style.setProperty('--say', RANK[r].say); }
function tell(t) { const x = document.createElement('span'); x.className = 'pop'; x.textContent = t; $('#say').replaceChildren(x); }
function hello() { const u = RANK[rk + 1], n = u ? D.at[rk + 1] - landed() : 0; tell(!u ? `${D.first}, you've reached the top rank.` : n > 0 ? `${D.first}, ${n === 1 ? 'one more stamp' : num(n).toLowerCase() + ' more stamps'} to ${u.n}.` : `${D.first}, keep going.`); }
function foot() { const c = D.ch.find(x => x.q && x.s[2] === '0'), F = $('#foot'); F.innerHTML = c && at < 2 ? `<button class="big">Try the ${esc(label(c))} check</button>` : ''; if (F.firstChild) F.firstChild.onclick = () => { if (!busy) ask(c); }; }
function turn(k) {
  at = Math.max(0, Math.min(2, k)); const la = $('#la').style, lb = $('#lb').style; $('#book').classList.toggle('open', at > 0); la.transform = at > 0 ? 'translateZ(1px) rotateY(-180deg)' : 'translateZ(3px)'; lb.transform = at > 1 ? 'translateZ(3px) rotateY(-180deg)' : 'translateZ(2px)'; $('#bk').hidden = at === 0; $('#fw').hidden = at === 2; reach(); foot();
  if (at === 2 && D.line && !D.read) { D.read = 1; op('read'); cover(); }
}
function draw() { world(rk); cover(); pages(); foot(); }

/* ---------- stamps land ---------- */
const nap = t => new Promise(ok => setTimeout(ok, quiet() ? Math.min(t, 250) : t));
async function land() {
  const L = []; D.ch.forEach(c => [...c.s].forEach((x, k) => { if (x === '1') L.push([c, k]); })); if (!L.length || busy) return; busy = true; foot();
  if (at !== 1) { turn(1); await nap(1050); }
  for (const [c, k] of L) {
    c.s = c.s.slice(0, k) + '2' + c.s.slice(k + 1); fresh = { c, k }; pages(); const B = $('#book'); B.classList.remove('quake'); void B.offsetWidth; B.classList.add('quake'); await nap(420); tell(SAY[k](c)); spark(k === 2 ? 26 : 10, .5, .5); await nap(2100);
  }
  op('seen'); fresh = null; const now = Math.max(rk, rankOf(landed())), rose = now > rk; rk = now; busy = false; pages(); cover(); foot(); if (rose) rise(rk);
}
function rise(i) {
  const R = RANK[i], U = $('#up'); U.style.backgroundImage = `url(img/s${i}.webp)`; U.innerHTML = `<div class="rays"></div><div class="mid"><img class="bg1" src="img/b${i}.webp" alt=""><h1>${R.n} ${esc(D.first)}</h1><p class="msg" style="margin:0">${R.msg(num(landed()))}</p><img class="hero" alt=""><button>See my passport</button></div>`; U.classList.add('on'); document.body.classList.add('up'); put('#up .hero', i, 'jump');
  [900, 1500, 2300].forEach((t, j) => setTimeout(() => U.classList.contains('on') && spark(60, [.5, .25, .75][j], .3), t)); const b = $('#up button'); b.onclick = () => { U.classList.remove('on'); document.body.classList.remove('up'); ps.length = 0; draw(); turn(0); hello(); }; setTimeout(() => b.focus({ preventScroll: true }), quiet() ? 50 : 2300);
}

/* ---------- one chapter ---------- */
const IC = { in: 'M12 15V4M7.500 8.500L12 4l4.500 4.500M4.500 14v6h15v-6', fix: 'M4 20l1.200-5L16.600 3.600a1.700 1.700 0 0 1 2.400 0l1.400 1.400a1.700 1.700 0 0 1 0 2.400L9 18.800z', q: 'M12 3l2.700 5.900 6.300.8-4.600 4.400 1.200 6.300-5.600-3.100-5.600 3.100 1.200-6.300L3 9.700l6.300-.8z', ok: 'M5 12.500l5 5L20 7' }, ic = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${IC[n]}"/></svg>`;
function chap(c) {
  const [n, inn, ret, fixed] = c.has, done = k => c.s[k] !== '0', row = (k, i, t, s, b = '') => `<li><span class="dot ${done(k) ? 'ok' : ''}">${ic(done(k) ? 'ok' : i)}</span><span><b>${t}</b>${s}</span>${b}</li>`, C = $('#chap');
  C.innerHTML = `<div class="sheet"><button class="shut" aria-label="Close"><svg viewBox="0 0 24 24" width="30" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button><h2>${esc(c.num ? 'Ch ' + c.num + ' ' : '')}${esc(c.n)}</h2><ul>${row(0, 'in', 'Hand in everything', done(0) ? 'Done' : n ? `${inn} of ${n} in${inn === n ? '. Lands when the chapter ends' : ''}` : 'No homework yet')}${row(1, 'fix', 'Do your corrections', done(1) ? 'Done' : ret ? `${fixed} of ${ret} done${fixed === ret ? '. Lands when the chapter ends' : ''}` : 'After your work is marked')}${row(2, 'q', 'Pass the check', done(2) ? `Best: ${round(c.b * 100)}%` : c.q ? (c.t ? `Best so far: ${round(c.b * 100)}%. You need 80%` : '5 questions. Try as many times as you like') : 'Not ready yet', c.q ? `<button class="big ${done(2) ? 'lite' : ''}">${done(2) ? 'Practise' : c.t ? 'Try again' : 'Start'}</button>` : '')}</ul></div>`;
  C.classList.add('on'); const shut = () => C.classList.remove('on'); C.querySelector('.shut').onclick = shut; C.onclick = e => { if (e.target === C) shut(); }; const b = C.querySelector('.big'); if (b) b.onclick = () => { b.disabled = true; ask(c); }; C.querySelector('.shut').focus({ preventScroll: true });
}

/* ---------- the check ---------- */
function ask(c) { if (Q && Q.wait) return; Q = { wait: true, c }; const b = $('#foot .big'); if (b) { b.disabled = true; b.textContent = 'Getting your questions'; } sent = 'ask'; op('ask', c.k); }
function begin(a) { $('#chap').classList.remove('on'); Q = { c: Q && Q.c || D.ch.find(x => x.k === a.k), a, i: 0, x: a.q.map(() => -1) }; const Z = $('#quiz'); Z.style.backgroundImage = `url(img/s${rk}.webp)`; Z.classList.add('on'); show(); foot(); }
function show() {
  const Z = $('#quiz'), { a, i, x } = Q, q = a.q[i], all = x.every(v => v >= 0), pic = q.i ? `<img src="q/${esc(q.i)}" alt="">` : q.g || '';
  Z.innerHTML = `<div class="dots" role="group" aria-label="Questions">${x.map((v, j) => `<button data-j="${j}" class="${j === i ? 'on' : ''} ${v >= 0 ? 'set' : ''}" aria-label="Question ${j + 1}${v >= 0 ? ', answered' : ''}"></button>`).join('')}</div><div class="q ${pic ? '' : 'no'}"><div>${q.c ? `<p>${esc(q.c)}</p>` : ''}<h2>${esc(q.q)}</h2></div>${pic ? `<div class="pic">${pic}</div>` : ''}<div class="ans ${x[i] >= 0 ? 'set' : ''}">${q.o.map((o, j) => `<button data-o="${j}" aria-pressed="${x[i] === j}">${esc(o)}</button>`).join('')}</div></div><div class="q-end">${all ? '<button class="big" id="hand">Hand in</button>' : ''}</div>`;
  Z.scrollTop = 0; Z.querySelectorAll('[data-j]').forEach(b => b.onclick = () => { Q.i = +b.dataset.j; show(); }); Z.querySelectorAll('[data-o]').forEach(b => b.onclick = () => { if (Q.lock) return; const was = Q.x[Q.i]; Q.x[Q.i] = +b.dataset.o; const nx = Q.x.findIndex(v => v < 0); show(); if (was < 0 && nx >= 0) { Q.lock = 1; setTimeout(() => { if (Q) { Q.lock = 0; if (Q.x) { Q.i = nx; show(); } } }, 420); } });
  const h = $('#hand'); if (h) h.onclick = () => { h.disabled = true; h.textContent = 'Marking'; Q.lock = 1; sent = 'mark'; op('mark', JSON.stringify({ id: a.id, a: x })); };
}
function result(m) {
  const Z = $('#quiz'), c = Q.c, a = Q.a, x = Q.x, wrong = m.back.map((b, i) => ({ b, q: a.q[i], v: x[i] })).filter(o => !o.b.ok), need = a.need - m.right, star = ok => `<svg viewBox="0 0 60 60" aria-hidden="true"><path d="${pts(30, 32, 27)}" fill="${ok ? '#FFB400' : '#fff'}" stroke="${ok ? '#C98B00' : '#9DB8C8'}" stroke-width="3" stroke-linejoin="round"/></svg>`;
  Z.innerHTML = `<div class="dots"></div><div class="res"><div class="stars" role="img" aria-label="${m.right} of ${m.of} right">${m.back.map(b => star(b.ok)).join('')}</div><h2>${m.got ? `You got ${esc(label(c))}` : m.right ? `${num(m.right)} right so far` : 'Not yet'}</h2><p>${m.got ? (wrong.length ? 'One to look at before you go.' : 'Every question right. Your practice worked.') : `${need === 1 ? 'One more' : num(need) + ' more'} and you've got it. Read these first, then try some new ones.`}</p>${wrong.length ? `<div class="why">${wrong.map(o => `<div><b>${esc(o.q.q)}</b><span>${esc(o.b.f)}</span>${o.b.r && o.b.r !== o.b.f ? `<span>${esc(o.b.r)}</span>` : ''}</div>`).join('')}</div>` : ''}</div><div class="q-end">${m.got ? '<button class="big" id="fin">Back to my passport</button>' : '<button class="big" id="more">Try new questions</button><button class="big lite" id="fin">Later</button>'}</div>`;
  Z.scrollTop = 0; if (m.got) spark(40, .5, .3); const end = () => { Z.classList.remove('on'); Q = null; pages(); foot(); if (cnt(v => v === '1')) land(); else { turn(1); hello(); } }; $('#fin').onclick = end; const mo = $('#more'); if (mo) mo.onclick = () => { mo.disabled = true; mo.textContent = 'Getting your questions'; Q = { wait: true, c }; sent = 'ask'; op('ask', c.k); };
}

/* ---------- stars ---------- */
const cv = $('#fx'), g = cv.getContext('2d'); let ps = [], raf = 0; const size = () => { const d = Math.min(2, devicePixelRatio || 1); cv.width = innerWidth * d; cv.height = innerHeight * d; g.setTransform(d, 0, 0, d, 0, 0); }; addEventListener('resize', size); size();
function spark(n, x, y) { if (quiet()) return; for (let i = 0; i < n; i++) { const a = Math.random() * TAU, v = 3 + Math.random() * 9; ps.push({ x: innerWidth * x, y: innerHeight * y, vx: cos(a) * v, vy: sin(a) * v - 5, r: 5 + Math.random() * 10, a: Math.random() * 6, s: (Math.random() - .5) * .24, t: 1, c: ['#FFC21F', '#FFFFFF', '#FF6B4A', '#6BE3D2'][i % 4] }); } if (!raf) raf = requestAnimationFrame(tick); }
function tick() { g.clearRect(0, 0, innerWidth, innerHeight); ps = ps.filter(p => p.t > 0 && p.y < innerHeight + 30); for (const p of ps) { p.x += p.vx; p.y += p.vy; p.vy += .22; p.vx *= .985; p.a += p.s; p.t -= .009; g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.globalAlpha = Math.min(1, p.t * 2.4); g.fillStyle = p.c; g.beginPath(); for (let i = 0; i < 10; i++) { const q = i % 2 ? p.r * .45 : p.r, b = i * PI / 5; g.lineTo(q * sin(b), -q * cos(b)); } g.fill(); g.restore(); } raf = ps.length ? requestAnimationFrame(tick) : 0; if (!raf) g.clearRect(0, 0, innerWidth, innerHeight); }

/* ---------- presses, and what the hub sends ---------- */
$('#bk').onclick = () => { if (!busy) turn(at - 1); }; $('#fw').onclick = () => { if (!busy) turn(at + 1); }; $('#cover').onclick = () => { if (!busy) turn(1); };
function leave() { if ($('#up').classList.contains('on')) { $('#up button').click(); return; } if ($('#chap').classList.contains('on')) { $('#chap').classList.remove('on'); return; } if ($('#quiz').classList.contains('on')) { const f = $('#fin'); if (f) { f.click(); return; } if (Q && Q.lock) return; $('#quiz').classList.remove('on'); Q = null; foot(); return; } up({ pass: 'close' }); }
$('#x').onclick = leave;
addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); leave(); } if (busy || document.querySelector('#up.on,#chap.on,#quiz.on')) return; if (e.key === 'ArrowRight') turn(at + 1); if (e.key === 'ArrowLeft') turn(at - 1); });
$('#stage').onpointermove = e => { if (quiet() || at || e.pointerType !== 'mouse') return; const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5, b = $('#book').style; b.setProperty('--ry', x * 24 + 'deg'); b.setProperty('--rx', -y * 14 + 'deg'); $('#cover').style.setProperty('--sx', (40 + x * 26) + '%'); };
let tt = 0; const toast = t => { const e = $('#toast'); e.textContent = t; e.hidden = false; clearTimeout(tt); tt = setTimeout(() => { e.hidden = true; }, 4500); };
addEventListener('message', e => {
  if (e.source !== parent || !e.data || !e.data.pass) return; const m = e.data;
  if (m.pass === 'open') { calm = !!m.calm; document.body.classList.toggle('calm', calm); D = m.srv; rk = rankOf(landed()); if (!cnt(x => x === '1')) rk = Math.max(rk, D.r); draw(); turn(0); hello(); $('#wait').remove(); if (cnt(x => x === '1')) { busy = true; setTimeout(() => { busy = false; land(); }, quiet() ? 300 : 1500); } }
  else if (m.pass === 'ask') begin(m.ask);
  else if (m.pass === 'state' && m.srv) { const s = m.srv; if (s.mark && Q && Q.a) { D = s; result(s.mark); } }
  else if (m.pass === 'err') { toast(m.t || 'That did not work. Try again.'); if (sent === 'mark' && Q && Q.a && !/timed out/.test(m.t || '')) { Q.lock = 0; show(); } else { Q = null; $('#quiz').classList.remove('on'); const b = $('#chap .big'); if (b) b.disabled = false; foot(); } sent = ''; }
});
up({ pass: 'ready' });
})();
