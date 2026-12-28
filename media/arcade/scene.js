/* The bay: one main menu. The slides the teacher gave float in an open box; five things stand on the jetty.
   Only the water, the clouds and the box move. Nothing plays when something is pressed. */
class Bay {
  constructor() { this.W = 1180; this.H = 820; this.v = null; this.t = 0; this.hover = null; this.plane = 'a_plane'; }
  size(W, H) {
    this.W = W; this.H = H; const P = this.P = H > W; this.hz = P ? H * .43 : H * .445; const m = HUB.meta.a_plate, hf = this.hf = .486;
    this.ps = max(W * 1.04 / m.w, this.hz * 1.04 / (hf * m.h), (H - this.hz) * 1.03 / ((1 - hf) * m.h));
    this.by = P ? H * .815 : H * .80; this.wl = P ? H * .735 : H * .715; this.hx = P ? W * .52 : W * .665; this.hk = P ? min(W * .125, H * .086) : min(H * .112, W * .070);
    this.ik = min(H * (P ? .054 : .068), W * (P ? .080 : .062)); this.iy = P ? H * .878 : H * .895;
  }
  ix(i, n) { const { W, P } = this; return W * mix(P ? .115 : .125, P ? .90 : .885, i / (n - 1)); }
  /* where slide number i of the box stands: 0 floats in front, the others wait behind it */
  card(i) { const k = this.hk, t = this.t, bob = this.still ? 0 : sin(t * 1.25 + i * .9) * k * (i ? .03 : .07); return i === 0 ? [this.hx - k * .04, this.wl - k * 1.50 + bob, k] : [this.hx + k * (i === 1 ? .92 : -.98), this.wl - k * (i === 1 ? 2.34 : 2.46) + bob, k * .84]; }
  quad(i) { const m = HUB.meta.n_card, [x, y, k] = this.card(i), s = k / m.ppu, P = a => [x + (m.an[a][0] - m.ox) * s, y + (m.an[a][1] - m.oy) * s]; return { a: P('tl'), b: P('tr'), c: P('bl') }; }
  hits() {
    const { W, H, v } = this, L = []; if (!v) return L;
    [...v.box.keys()].reverse().forEach(i => { const q = this.quad(i), x = min(q.a[0], q.c[0]), y = min(q.a[1], q.b[1]), w = q.b[0] - x; L.push({ id: 'slide-' + i, say: 'Open the slides: ' + v.box[i][2], x, y, w, h: i ? this.hk * 1.0 : q.c[1] - y + this.hk * 1.1 }); });
    v.icons.forEach((o, i) => { const n = v.icons.length; L.push({ id: o.id, say: o.say || o.l, x: this.ix(i, n) - W * (this.P ? .092 : .088), y: this.iy - this.ik * 2.5, w: W * (this.P ? .184 : .176), h: H - this.iy + this.ik * 2.5 }); }); return L;
  }
  sky(c, hz) { const { W, H, t } = this, U = max(W, H * .8);[[0, .10, .10, .150, .006], [1, .56, .245, .105, .004], [2, .86, .13, .135, .008], [1, .30, .30, .07, .003]].forEach(([n, x, y, s, v]) => { const X = ((x + t * v + .3) % 1.6) - .3; put(c, 'a_cloud' + n, X * W, y / .42 * hz, U * s / 5, { a: .96 }); }); }
  glints(c) {
    const { W, H, t, hz, by } = this; c.save(); c.fillStyle = '#fff';
    for (let i = 0; i < 56; i++) { const d = pow(rand(i), 1.7), y = mix(hz + H * .02, by, d), x = ((rand(i + 50) + t * .004 * (.3 + d)) % 1) * W, w = (.012 + .05 * d) * W * (.6 + rand(i + 9)), a = pow(max(0, sin(t * (.7 + rand(i + 3)) + i * 2.4)), 5); if (a < .03) continue; c.globalAlpha = a * .75; c.beginPath(); c.ellipse(x, y, w * .5, max(.8, w * .035), 0, 0, TAU); c.fill(); }
    c.restore();
  }
  mirror(c, name, x, y, k, a = .30, n = 26) {
    const m = HUB.meta[name], i = HUB.img[name]; if (!i || !m) return; const s = k / m.ppu, t = this.t, sh = m.h / n, dh = sh * s * .62; c.save(); const a0 = c.globalAlpha;
    for (let j = 0; j < n; j++) { const y1 = y + (m.h - m.oy) * s + j * dh; if (y1 > this.by + 4) break; c.globalAlpha = a0 * a * (1 - j / n * .75); c.drawImage(i, 0, m.h - (j + 1) * sh, m.w, sh, x - m.ox * s + sin(j * .55 - t * 2.1) * (1 + j * .28) * this.H / 820 * min(1, k / 40), y1 + dh + .6, m.w * s, -(dh + 1.2)); }
    c.restore();
  }
  ripples(c, x, y, w) { c.save(); c.strokeStyle = '#fff'; for (let i = 0; i < 3; i++) { const u = ((this.t * .22 + i / 3) % 1); c.globalAlpha = (1 - u) * .55 * min(1, u * 6); c.lineWidth = 2.6 * (1 - u) + .6; c.beginPath(); c.ellipse(x, y, w * (.80 + u * .55), w * (.80 + u * .55) * .13, 0, 0, TAU); c.stroke(); } c.restore(); }
  prop(c, x, y, k, rot) {
    const a0 = HUB.meta.a_plane, u0 = a0.an, s0 = k / a0.ppu, h = [(u0.hub[0] - a0.ox) * s0, (u0.hub[1] - a0.oy) * s0], u = [(u0.ph[0] - u0.hub[0]) * s0, (u0.ph[1] - u0.hub[1]) * s0], v = [(u0.pv[0] - u0.hub[0]) * s0, (u0.pv[1] - u0.hub[1]) * s0], t = this.t;
    c.save(); c.translate(x, y); c.rotate(rot); c.transform(u[0], u[1], v[0], v[1], h[0], h[1]); const g = c.globalAlpha; c.globalAlpha = g * .18; c.fillStyle = '#12406B'; c.beginPath(); c.arc(0, 0, 1, 0, TAU); c.fill(); for (let i = 0; i < 3; i++) { const a = t * 9 + i * TAU / 3; c.globalAlpha = g * .5; c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, .97, a, a + .30); c.closePath(); c.fill(); } c.restore();
  }
  /* one slide, painted onto the face of its 3D card */
  face(c, i, s) {
    const q = this.quad(i), w = 1000, h = 626, [ch, no, t, pic] = s, C = HUB.chapters[ch - 1]; c.save(); c.transform((q.b[0] - q.a[0]) / w, (q.b[1] - q.a[1]) / w, (q.c[0] - q.a[0]) / h, (q.c[1] - q.a[1]) / h, q.a[0], q.a[1]);
    c.fillStyle = C.col; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.14)'; c.beginPath(); c.arc(820, 420, 330, 0, TAU); c.save(); c.clip(); c.fillRect(0, 0, w, h); c.restore();
    const m = HUB.meta[pic]; if (m && HUB.img[pic]) { const k = min(420 / m.w, 400 / m.h); c.drawImage(HUB.img[pic], 760 - m.w * k / 2, 575 - m.h * k, m.w * k, m.h * k); }
    words(c, no, 56, 132, 'HubBay', i ? 104 : 88, '#fff'); if (!i) { const L = wrap(c, t, 'HubBay', 92, 560); L.forEach((l, j) => words(c, l, 56, 262 + j * 96, 'HubBay', 92, '#fff')); } else words(c, 'Chap ' + ch, w - 56, 122, 'HubBay', 76, '#fff', 'right'); c.restore();
  }
  title(c, v) {
    const { W, H, P } = this, m = min(W, H), s = fitSize(c, v.word, 'HubBay', P ? W * .145 : H * .165, W * (P ? .88 : .42)), x = P ? W / 2 : W * .055, al = P ? 'center' : 'left', y = P ? H * .115 : H * .185, s2 = max(26, m * .044);
    words(c, v.word, x, y, 'HubBay', s, HUB.ink, al); wrap(c, v.line, 'HubBayText', s2, W * (P ? .86 : .43)).forEach((l, i) => words(c, l, x + (P ? 0 : s * .03), y + s * .22 + s2 * (.95 + i * 1.2), 'HubBayText', s2, HUB.ink, al));
  }
  draw(c) {
    const { W, H, t, v } = this; if (!v) return; const m = HUB.meta.a_plate, ps = this.ps, dx = sin(t * .16) * W * .006, k = this.hk;
this.bay(c, dx);
    // the student's own plane, moored
    const px = this.P ? W * .165 : W * .215, py = this.P ? H * .492 : H * .665, pk = this.P ? H * .0205 : H * .046, pb = sin(t * 1.1) * pk * .05; this.ripples(c, px, py, pk * 3.4); this.mirror(c, this.plane, px, py, pk, .30, 14); put(c, this.plane, px, py + pb, pk, { rot: sin(t * .8) * .008 }); this.prop(c, px, py + pb, pk, 0);
    // the open box and its slides
    const bx = this.hx, by = this.wl + sin(t * 1.25) * k * .03; this.ripples(c, bx, by + k * .30, k * 2.9); this.mirror(c, 'n_boxf', bx, by, k, .26); put(c, 'n_boxb', bx, by, k);
    [2, 1].forEach(i => { if (v.box[i]) { const [x, y, q] = this.card(i); put(c, 'n_card', x, y, q); this.face(c, i, v.box[i]); } });
    if (v.box[0]) { const hv = this.hover === 'slide-0' ? 1 : 0, [x, y, q] = this.card(0); c.save(); if (hv) c.translate(0, -k * .06); put(c, 'n_card', x, y, q); this.face(c, 0, v.box[0]); c.restore(); }
    put(c, 'n_boxf', bx, by, k);
    // the jetty and the five things on it
    this.jetty(c, dx);
    v.icons.forEach((q, i) => {
      const X = this.ix(i, v.icons.length), hv = this.hover === q.id ? 1.06 : 1, s = max(20, min(W, H) * .031), L = q.l.split('|'), two = this.P && L.length > 1; put(c, q.pic, X, this.iy, this.ik * (q.k || 1) * hv);
      if (q.n) { const r = s * .82, tx = X + this.ik * 1.12, ty = this.iy - this.ik * 1.85; c.fillStyle = '#D93A1E'; c.beginPath(); rr(c, tx - r * .95, ty - r, r * 1.9, r * 2, r * .5); c.fill(); words(c, String(q.n), tx, ty + s * .38, 'HubBay', s * 1.1, '#fff', 'center'); }
      if (two) L.forEach((l, j) => words(c, l, X, this.iy + (H - this.iy) * .42 + s * (.35 + j * 1.0), 'HubBay', s, '#fff', 'center')); else words(c, L.join(' '), X, this.iy + (H - this.iy) * .5 + s * .55, 'HubBay', s, '#fff', 'center');
    }); c.restore();
    const f = this.P ? W * .052 : min(W * .050, H * .060); put(c, 'a_frond', W * (this.P ? 1.10 : 1.02), -H * (this.P ? .035 : .05), f, { sx: -1, rot: .16 + sin(t * .8) * .022 + sin(t * 1.7) * .008 }); this.title(c, v);
  }
  bay(c, dx) { const { W, H } = this, m = HUB.meta.a_plate, ps = this.ps;
    c.drawImage(HUB.img.a_plate, W / 2 - m.w * ps / 2 + dx, this.hz - this.hf * m.h * ps, m.w * ps, m.h * ps); this.sky(c, this.hz); this.glints(c); const g = c.createLinearGradient(0, 0, 0, this.hz); g.addColorStop(0, 'rgba(255,255,255,.34)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, W, this.hz);
  }
  jetty(c, dx) { const { W, H } = this;  // leaves the canvas saved, so what stands on it moves with it
    const bm = HUB.meta.a_board, bw = max(W * 1.06, (H - this.by) * bm.w / bm.h); c.save(); c.translate(-dx * 2.2, 0); c.fillStyle = '#0B5B78'; c.globalAlpha = .28; c.fillRect(-W * .1, this.by + 2, W * 1.3, H * .02); c.globalAlpha = 1; c.fillStyle = '#4A2A17'; c.fillRect(-W * .1, this.by + H * .012, W * 1.3, H); c.drawImage(HUB.img.a_board, W / 2 - bw / 2, this.by, bw, bw * bm.h / bm.w);
  }
  /* the same bay behind the homework line and the arcade, held still */
  deck(c) { this.bay(c, 0); this.jetty(c, 0); c.restore(); }
  arcade(c, o) {
    const { W, H, P } = this, D = HUB.dress, x1 = W * (P ? .50 : .265), y1 = H * (P ? .425 : .79), w1 = P ? W * .96 : W * .53, x2 = W * (P ? .50 : .755), y2 = H * (P ? .845 : .80), k = P ? min(H * .26 / 5.4, W * .10) : min(H * .60 / 5.4, W * .075); this.bay(c, 0);
    const i = HUB.sheets_.isle && HUB.sheets_.isle.i; if (i) { const h = w1 * i.height / i.width; c.drawImage(i, x1 - w1 / 2, y1 - h, w1, h); } this.ripples(c, x2, y2 + k * .3, k * 2.6); HUB.bit(c, 'pod', 0, x2, y2, k * .92); D.stand(c, o, 15, x2, y2, k);
  }
  /* behind an open screen: bright, still air */
  inner(c) { const { W, H } = this, g = c.createLinearGradient(0, 0, 0, H), U = max(W, H * .9); g.addColorStop(0, '#8FD8F3'); g.addColorStop(.6, '#C9EFF8'); g.addColorStop(1, '#F4FCFF'); c.fillStyle = g; c.fillRect(0, 0, W, H);[[1, .2, .98, .34], [0, .75, 1.03, .40], [2, .05, 1.08, .40], [1, 1.0, 1.08, .44]].forEach(([n, x, y, s]) => put(c, 'a_cloud' + n, x * W, y * H, U * s / 5)); }
}
function wrap(c, s, font, size, wide) { c.save(); c.font = `${size}px ${font}`; const L = []; let l = ''; s.split(' ').forEach(w => { const q = l ? l + ' ' + w : w; if (l && c.measureText(q).width > wide) { L.push(l); l = w; } else l = q; }); if (l) L.push(l); c.restore(); return L; }
if (typeof module !== 'undefined') globalThis.Bay = Bay;
