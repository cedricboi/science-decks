/* Small drawing helpers. Everything is painted from the time alone, using only movement, size and see-through (no blur). */
const HUB = { img: {}, meta: {} };

const PI = Math.PI, TAU = PI * 2, { sin, cos, min, max, abs, pow, hypot, floor, round, sqrt } = Math;
const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x;
const mix = (a, b, t) => a + (b - a) * t;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const E = {
  out: t => 1 - pow(1 - t, 3), in: t => t * t * t, io: t => t < .5 ? 4 * t * t * t : 1 - pow(-2 * t + 2, 3) / 2,
  back: t => 1 + 2.4 * pow(t - 1, 3) + 1.4 * pow(t - 1, 2), sine: t => .5 - .5 * cos(PI * t),
  spring: t => t >= 1 ? 1 : 1 - Math.exp(-6 * t) * cos(11 * t)
};
const rand = n => { const x = sin(n * 127.1 + 11.7) * 43758.5453; return x - floor(x); };

/* a trimmed picture placed by its own origin; k is screen pixels for one unit of the model */
function put(c, name, x, y, k, o = {}) {
  const m = HUB.meta[name], i = HUB.img[name]; if (!i || !m) return;
  const s = k / m.ppu * m.sc, r = o.rot || 0, sx = (o.sx ?? 1), sy = (o.sy ?? 1), a = c.globalAlpha;
  c.save(); c.translate(x, y); if (r) c.rotate(r); if (sx !== 1 || sy !== 1) c.scale(sx, sy);
  if (o.a !== undefined) c.globalAlpha = a * o.a;
  c.drawImage(i, -m.ox / m.sc * s, -m.oy / m.sc * s, m.w / m.sc * s, m.h / m.sc * s); c.restore();
}
function words(c, s, x, y, font, size, col, al = 'left', a = 1) {
  if (!s || a <= 0) return 0;
  c.save(); c.font = `${size}px ${font}`; c.textAlign = al; c.textBaseline = 'alphabetic'; c.fillStyle = col; c.globalAlpha *= a; c.fillText(s, x, y); const w = c.measureText(s).width; c.restore(); return w;
}
function fitSize(c, s, font, size, wide) { c.save(); c.font = `${size}px ${font}`; const w = c.measureText(s).width; c.restore(); return w > wide ? size * wide / w : size; }
function rr(c, x, y, w, h, r) { r = min(r, w / 2, h / 2); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function arrow(c, x, y, s, col, a = 1) { c.save(); c.globalAlpha *= a; c.strokeStyle = col; c.lineWidth = s * .2; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(x + s, y); c.lineTo(x, y); c.moveTo(x + s * .42, y - s * .42); c.lineTo(x, y); c.lineTo(x + s * .42, y + s * .42); c.stroke(); c.restore(); }

if (typeof module !== 'undefined') Object.assign(globalThis, { HUB, PI, TAU, sin, cos, min, max, abs, pow, hypot, floor, round, sqrt, clamp, mix, seg, E, rand, put, words, fitSize, rr });
