/* My avatar: the pieces, how they go together, and the dressing room on the dock. */
HUB.dress = (() => {
  const T = { free: 0, common: 1, rare: 2, epic: 3, legendary: 4, mythic: 5 }, TN = { common: 'Common', rare: 'Rare', epic: 'Epic', legendary: 'Legendary', mythic: 'Mythic' }, TC = { common: '#5F7488', rare: '#1677D2', epic: '#7A3FD0', legendary: '#C77700', mythic: '#D61F86' };
  const L = `skin||free|;face_smile|Smile|free|;face_grin|Grin|free|;face_cool|Cool|free|;face_determined|Focused|free|;face_wink|Wink|free|;face_sleepy|Sleepy|free|
;hair_short|Short|free|;hair_swoop|Swoop|free|;hair_buzz|Buzz|free|;hair_spiky|Spiky|free|;hair_bob|Bob|free|;hair_long|Long|free|;hair_ponytail|Ponytail|free|;hair_buns|Buns|free|;hair_afro|Afro|free|
;top_tee|Tee|free|;bottom_joggers|Joggers|free|;shoes_trainers|Trainers|free|
;top_hoodie|Hoodie|common|street;bottom_jeans|Jeans|common|street;bottom_cargo|Cargos|common|street;shoes_boots|Boots|common|street;hat_cap|Cap|common|street;hat_bucket|Bucket hat|common|street;hat_beanie|Beanie|common|street;eyes_round|Round glasses|common|street;eyes_shades|Shades|common|street;back_pack|Backpack|common|street;hand_boba|Bubble tea|common|street
;top_varsity|Varsity jacket|rare|street;top_puffer|Puffer jacket|rare|street;shoes_hightop|High-tops|rare|street;hat_phones|Headphones|rare|street;back_guitar|Guitar|epic|street
;eyes_goggles|Lab goggles|common|legend;top_labcoat|Lab coat|rare|legend;hat_grad|Grad cap|rare|legend;hand_flask|Bubbling flask|epic|legend;bottom_knight|Knight greaves|common|legend;shoes_knight|Steel boots|common|legend;hand_shield|Star shield|rare|legend;back_cape|Red cape|rare|legend;hat_knight|Knight helmet|epic|legend;top_knight|Knight armour|legendary|legend
;shoes_diver|Lead boots|common|explore;bottom_diver|Diving trousers|common|explore;top_diver|Diving suit|rare|explore;back_tanks|Air tanks|rare|explore;hat_pilot|Pilot goggles|rare|explore;shoes_astro|Moon boots|common|explore;bottom_astro|Space trousers|rare|explore;top_pilot|Pilot jacket|epic|explore;hat_diver|Brass helmet|epic|explore;top_astro|Space suit|epic|explore;hat_astro|Space helmet|legendary|explore;back_jet|Jetpack|legendary|explore
;hat_nova|Supernova crown|mythic|all;top_nova|Supernova armour|mythic|all;bottom_nova|Supernova greaves|mythic|all;shoes_nova|Comet boots|mythic|all;back_nova|Nebula wings|mythic|all
;top_jersey|Football jersey|common|street;top_denim|Denim jacket|common|street;top_flannel|Checked shirt|common|street;top_batik|Batik shirt|rare|street;top_galaxy|Galaxy hoodie|legendary|street;bottom_shorts|Shorts|common|street;bottom_track|Track pants|common|street;shoes_slides|Slides|common|street;shoes_skate|Skate shoes|common|street;shoes_gold|Gold trainers|legendary|street;hat_back|Snapback|rare|street;hat_durian|Durian helmet|epic|street;eyes_aviator|Aviators|common|street;back_board|Skateboard|rare|street;hand_kopi|Iced kopi|common|street;hand_ball|Basketball|rare|street;pet_cat|Cat|rare|street;pet_dog|Puppy|epic|street
;hat_explorer|Explorer hat|common|explore;top_vest|Field vest|common|explore;bottom_trek|Hiking trousers|common|explore;shoes_trek|Hiking boots|common|explore;hand_spyglass|Spyglass|common|explore;eyes_snorkel|Snorkel mask|rare|explore;hat_captain|Captain\u2019s cap|rare|explore;back_surf|Surfboard|rare|explore;hat_pirate|Pirate hat|rare|explore;top_captain|Captain\u2019s coat|epic|explore;back_glider|Glider wings|epic|explore;pet_penguin|Penguin|rare|explore;pet_turtle|Turtle|rare|explore;pet_otter|Otter|epic|explore;pet_axolotl|Axolotl|epic|explore;pet_jelly|Sky jellyfish|legendary|explore
;bottom_ninja|Ninja trousers|common|legend;shoes_ninja|Ninja shoes|common|legend;hand_magnet|Magnet|common|legend;top_ninja|Ninja jacket|rare|legend;hat_ninja|Ninja hood|rare|legend;back_scroll|Great scroll|rare|legend;hat_wizard|Wizard hat|rare|legend;hat_viking|Viking helmet|rare|legend;hand_atom|Pocket atom|rare|legend;pet_owl|Owl|rare|legend;top_wizard|Wizard robe|epic|legend;hand_wand|Star wand|epic|legend;pet_robot|Robot|epic|legend;back_dragon|Dragon wings|legendary|legend;pet_dragon|Baby dragon|legendary|legend
;bottom_suit|Suit trousers|common|night;shoes_smart|Smart shoes|common|night;bottom_racer|Racing trousers|common|night;shoes_racer|Racing boots|common|night;eyes_mask|Party mask|common|night;hand_glow|Glow sticks|common|night;hand_lantern|Paper lantern|common|night;top_tux|Dinner jacket|rare|night;hat_top|Top hat|rare|night;top_neon|Neon jacket|rare|night;bottom_neon|Neon joggers|rare|night;eyes_led|LED shades|rare|night;hand_mic|Microphone|rare|night;pet_fox|Fox|rare|night;top_racer|Racing suit|epic|night;hat_racer|Racing helmet|epic|night;top_ringmaster|Ringmaster coat|epic|night;shoes_light|Light-up trainers|epic|night;back_boom|Boombox|epic|night;pet_drone|Drone|epic|night;pet_moon|Little moon|epic|night;hat_halo|Halo|legendary|night;back_phoenix|Phoenix wings|legendary|night
;hat_eclipse|Eclipse crown|mythic|all;top_eclipse|Eclipse armour|mythic|all;bottom_eclipse|Eclipse greaves|mythic|all;shoes_eclipse|Eclipse boots|mythic|all;back_eclipse|Eclipse ring|mythic|all;pet_whale|Star whale|mythic|all`;
  const IT = {}; L.replace(/\n/g, '').split(';').forEach(r => { const [id, n, t, p] = r.split('|'); IT[id] = { id, n, t, p, s: id.split('_')[0] }; });
  const PACKS = [['street', 'Street pack', 0], ['explore', 'Sea and sky pack', 2], ['legend', 'Lab and legends pack', 4], ['night', 'After dark pack', 1]], SELL = { common: 2, rare: 5, epic: 10, legendary: 25, mythic: 50 }, ODDS = [{ common: 7000, rare: 2300, epic: 600, legendary: 85, mythic: 15 }, { rare: 7600, epic: 1900, legendary: 410, mythic: 90 }];
  const COL = { skin: ['#F9D6B8', '#F0B78C', '#E3A877', '#C98B5E', '#A86B45', '#8D5A3B', '#6B4128', '#4C2D1C'], hair: ['#1E1512', '#3A241A', '#6B3F26', '#A8622E', '#D9A441', '#E9E3DA', '#C7372F', '#1677D2', '#17A35F', '#B04AD0'], kit: ['#FF5A3C', '#FFC21F', '#17B26A', '#0FA39A', '#1677D2', '#33415C', '#7A4BD8', '#FF7FB8', '#FFFFFF', '#1E2430'] };
  const tint = id => id === 'skin' ? 'skin' : IT[id].s === 'hair' ? 'hair' : ['top_tee', 'top_hoodie', 'bottom_joggers', 'shoes_trainers'].includes(id) ? IT[id].s : '';
  /* ---- pictures ---- */
  const im = {}, load = f => im[f] ? im[f].p : (im[f] = {}, im[f].p = new Promise(ok => { const i = new Image(); i.onload = () => { im[f].i = i; ok(i); }; i.onerror = () => ok(null); i.src = 'img/av/' + f + '.webp'; }));
  const mul = (() => { const C = new Map(); return (key, i, col) => { const k = key + col; if (C.has(k)) { const v = C.get(k); C.delete(k); C.set(k, v); return v; } const c = document.createElement('canvas'); c.width = i.naturalWidth || i.width; c.height = i.naturalHeight || i.height; const x = c.getContext('2d'); x.drawImage(i, 0, 0); x.globalCompositeOperation = 'multiply'; x.fillStyle = col; x.fillRect(0, 0, c.width, c.height); x.globalCompositeOperation = 'destination-in'; x.drawImage(i, 0, 0); C.set(k, c); if (C.size > 12) { const o = C.keys().next().value; C.get(o).width = 0; C.delete(o); } return c; }; })();
  const FULL = ['hat_diver', 'hat_knight', 'hat_racer'];
  function hairOf(o) { const h = o.hair || 'hair_short', k = h.slice(5); if (!o.hat || o.hat === 'hat_phones') return h; if (FULL.includes(o.hat) || o.hat === 'hat_ninja') return ''; if (o.hat === 'hat_halo') return h; if (o.hat === 'hat_astro') return ['short', 'swoop'].includes(k) ? h : 'hair_buzz'; if (o.hat === 'hat_nova' || o.hat === 'hat_eclipse') return ['bob', 'long', 'ponytail'].includes(k) ? h : 'hair_buzz'; return 'hair_' + (['bob', 'long', 'ponytail'].includes(k) ? k : 'short') + '_u'; }
  /* what is drawn, back to front, for a figure turned by a */
  function layers(o, a) {
    const f = Math.cos(a) > .02, c = o.c || {}, l = [['skin', c.skin || COL.skin[1]], [o.bottom || 'bottom_joggers', c.bottom || COL.kit[5]], [o.shoes || 'shoes_trainers', c.shoes || COL.kit[8]], [o.top || 'top_tee', c.top || COL.kit[0]]], h = hairOf(o);
    if (!FULL.includes(o.hat)) l.push([o.face || 'face_smile']); if (h) l.push([h, c.hair || COL.hair[1]]); if (o.eyes && !FULL.includes(o.hat)) l.push([o.eyes]);
    if (o.back) f ? l.unshift([o.back]) : l.push([o.back]); if (o.hat) l.push([o.hat]); if (o.hand) f ? l.push([o.hand]) : l.unshift([o.hand]); if (o.pet) l.push([o.pet]); return l;
  }
  const names = o => [...new Set([...layers(o, 0), ...layers(o, PI)].map(l => l[0]))], ready = o => Promise.all(names(o).map(n => load(n)));
  /* one cell of one sheet, standing at x, y, k pixels to a unit */
  function cell(c, n, col, w, i, x, y, k) {
    const m = HUB.avm[n], p = im[n]; if (!m || !p || !p.i) return; let r = w ? m.w[i] || m.w[i % 16] : m.r[i], s = k / (w ? m.q : m.p[i ? 1 : 0]); if (!r) return;
    const t = col && tint(n.replace('_u', '')) ? mul(n, p.i, col) : p.i; c.drawImage(t, r[0], r[1], r[2], r[3], x - r[4] * s, y - r[5] * s, r[2] * s, r[3] * s);
  }
  /* turn: 0 to 16, 15 is the resting side and has the sharpest picture */
  const stand = (c, o, t, x, y, k) => { const i = ((Math.round(t) % 16) + 16) % 16; layers(o, i / 16 * TAU).forEach(([n, col]) => { const q = n.startsWith('pet_'); cell(c, n, col, 0, i === 15 ? 0 : i + 1, q ? x + 1.72 * k : x, q ? y + .22 * k : y, k); }); };
  /* the small walking figure, put together once and kept */
  function bake(o, ppu = 40) {
    const cw = Math.ceil(5.2 * ppu), ch = Math.ceil(6.6 * ppu), c = document.createElement('canvas'); c.width = cw * 8; c.height = ch * 6; const x = c.getContext('2d');
    for (let i = 0; i < 48; i++) layers(o, i % 16 / 16 * TAU).filter(l => !l[0].startsWith('pet_')).forEach(([n, col]) => cell(x, n, col, 1, i, (i % 8 + .5) * cw, (Math.floor(i / 8) + 1) * ch - 1.0 * ppu, ppu)); return { c, cw, ch, ppu };
  }
  const walker = (c, b, dir, step, x, y, k) => { const i = ((Math.round(dir / TAU * 16) % 16) + 16) % 16 + 16 * step, s = k / b.ppu; c.drawImage(b.c, i % 8 * b.cw, Math.floor(i / 8) * b.ch, b.cw, b.ch, x - b.cw / 2 * s, y - (b.ch - b.ppu) * s, b.cw * s, b.ch * s); };
  const thumb = (n, px = 0) => { const [co, tot] = HUB.avt, t = HUB.avm[n].t, ro = Math.ceil(tot / co); return `<i class="th" style="background-size:${co * 100}% ${ro * 100}%;background-position:${co > 1 ? t % co / (co - 1) * 100 : 0}% ${ro > 1 ? Math.floor(t / co) / (ro - 1) * 100 : 0}%"></i>`; };
  /* three pieces from a pack; the third is always rare or better, and at least one is new while any are left */
  function draw(pack, S, rnd = Math.random, has = () => true) {
    const pool = {}; Object.values(IT).forEach(i => { if ((i.p === pack || i.p === 'all') && has(i.id)) (pool[i.t] = pool[i.t] || []).push(i.id); }); const out = [];
    for (let n = 0; n < 3; n++) { const o = ODDS[n < 2 ? 0 : 1], ks = Object.keys(o).filter(k => pool[k]); let r = rnd() * ks.reduce((a, k) => a + o[k], 0), t = ks[0]; for (const k of ks) { r -= o[k]; if (r < 0) { t = k; break; } } if (n === 2 && S.dry >= 24 && pool.legendary && t !== 'mythic') t = 'legendary'; let l = pool[t].filter(i => !out.includes(i)); if (!l.length) l = (n < 2 ? pool.common : [...(pool.rare || []), ...(pool.epic || []), ...(pool.legendary || [])]).filter(i => !out.includes(i)); out.push(l[floor(rnd() * l.length)]); }
    if (out.every(i => S.owned[i])) { const l = [...(pool.common || []), ...(pool.rare || [])].filter(i => !S.owned[i]); if (l.length) { const g = l[floor(rnd() * l.length)]; out[T[IT[g].t] > T.common ? 2 : 0] = g; } }
    S.dry = out.some(i => T[IT[i].t] > 3) ? 0 : (S.dry || 0) + 1; return out;
  }
  const START = { points: 340, plays: 3, dry: 3, owned: { top_hoodie: 2, bottom_jeans: 1, bottom_cargo: 1, shoes_hightop: 1, shoes_boots: 1, hat_cap: 1, hat_beanie: 1, eyes_shades: 1, back_pack: 1, top_varsity: 1, hand_boba: 1, hat_pilot: 1, eyes_goggles: 1, top_labcoat: 1 }, o: { face: 'face_smile', hair: 'hair_swoop', top: 'top_hoodie', bottom: 'bottom_jeans', shoes: 'shoes_hightop', back: 'back_pack', c: { skin: COL.skin[1], hair: COL.hair[1], top: '#FF5A3C', bottom: '#33415C', shoes: '#FFFFFF' } }, stickers: ['Nice!'], tickets: [], best: {} };
  return { IT, T, TN, TC, PACKS, SELL, ODDS, COL, tint, load, im, ready, stand, bake, walker, thumb, draw, START, layers };
})();

HUB.screens = HUB.screens || {};
HUB.screens.avatar = api => {
  const D = HUB.dress, { IT } = D, S = api.S.av, TABS = [['hat', 'Hats'], ['hair', 'Hair'], ['face', 'Face'], ['top', 'Tops'], ['bottom', 'Bottoms'], ['shoes', 'Shoes'], ['extra', 'Extras'], ['pet', 'Pets']], SL = { extra: ['eyes', 'back', 'hand'] };
  let tab = 'top', cv, c, W, H, P, dpr = 1, on = true, turn = 15, want = 15, spin = 0, t = 0, last = 0, trying = null, drag = null;
  const { esc, img, BACK } = api, own = id => IT[id].t === 'free' || S.owned[id] > 0, now = () => { const o = JSON.parse(JSON.stringify(S.o)); if (trying) o[IT[trying].s] = trying; return o; };
  const coin = `<img class="cn" src="img/fair/star.webp" alt="points">`;
  const list = () => Object.values(IT).filter(i => (SL[tab] || [tab]).includes(i.s)).sort((a, b) => own(b.id) - own(a.id) || D.T[a.t] - D.T[b.t]);
  const cols = () => tab === 'face' ? ['skin', D.COL.skin, 'Skin'] : tab === 'hair' ? ['hair', D.COL.hair, 'Hair colour'] : ['top', 'bottom', 'shoes'].includes(tab) && D.tint(now()[tab] || '') ? [tab, D.COL.kit, 'Colour'] : null;
  function html() {
    return `<div class="scr avr"><canvas id="gc" aria-label="Your avatar. Drag to turn it round."></canvas><div class="top"><button class="back" data-do="back" aria-label="Back">${BACK}</button><h1>My avatar</h1></div><div class="purse">${coin}<b id="pts">${S.points}</b><img class="cn tk2" src="img/fair/token.webp" alt="free tokens"><b id="tkn">${S.plays}</b></div><div class="acts" id="acts"></div><section class="rack" id="rack"></section></div>`;
  }
  function acts() {
    const e = document.getElementById('acts'); if (!e) return; const i = trying && IT[trying];
/* new pieces are only ever won, in packs from the carnival's booths */
    const lk = HUB.look(S), won = lk.pay(); if (won) { api.save(true); }
    const chip = i ? '' : `<p class="lk"><b>${lk.name}</b><span>${lk.done ? 'Done this week' : `Wear ${lk.need} from this pack, win`}</span>${lk.done ? '' : '<img src="img/fair/token.webp" alt="a free token">'}</p>`;
    if (won && api.gift) api.gift();
    e.innerHTML = i ? `<span class="nm">${i.n}<small style="color:${D.TC[i.t]}">${D.TN[i.t]}</small></span><button class="go" data-do="play:midway">${i.p === 'all' ? 'Win it at the carnival' : `Win it at ${{ street: 'Ring Toss', explore: 'Milk Bottles', legend: 'High Striker', night: 'the Shooting Gallery' }[i.p]}`}</button>` : `${chip}<button class="go" data-do="play:midway">Win a pack</button><button class="ql" data-av="mix">Mix it up</button>`;
  }
  function rack() {
    const e = document.getElementById('rack'); if (!e) return; document.getElementById('pts').textContent = S.points; acts(); document.getElementById('tkn').textContent = S.plays; const sc = e.querySelector('.tiles'), y = sc && sc.dataset.t === tab ? sc.scrollTop : 0;
    const o = now(), k = cols();
    e.innerHTML = `<nav class="rt" aria-label="Clothes">${TABS.map(([k, l]) => `<button data-av="tab:${k}" aria-pressed="${tab === k}">${l}</button>`).join('')}</nav><div class="tiles" data-t="${tab}">${['hat', 'extra', 'pet'].includes(tab) && (SL[tab] || [tab]).some(s => S.o[s]) ? `<button class="tl off" data-av="none"><span class="no"></span><small>Take off</small></button>` : ''}${list().map(i => { const h = own(i.id), w = o[i.s] === i.id; return `<button class="tl ${h ? '' : 'lock'}" data-av="put:${i.id}" aria-pressed="${w}" aria-label="${i.n}${h ? '' : ', not yours yet, try it on'}">${D.thumb(i.id)}<small>${i.n}</small></button>`; }).join('')}</div>${k ? `<div class="sws" role="group" aria-label="${k[2]}">${k[1].map(x => `<button data-av="col:${k[0]}:${x}" aria-label="${k[2]} ${x}" aria-pressed="${(S.o.c || {})[k[0]] === x}" style="--sw:${x}"></button>`).join('')}</div>` : ''}`; const n = e.querySelector('.tiles'); if (n) n.scrollTop = y;
  }
  const wear = () => D.ready(now(), 0).then(() => { still(); });
  function act(a) {
    const [d, x, y] = a.split(':');
    if (d === 'tab') { tab = x; trying = null; wear(); }
    if (d === 'put') { const s = IT[x].s; if (!own(x)) trying = trying === x ? null : x; else { trying = null; S.o[s] = x; if (!['face', 'hair'].includes(s)) twirl(); } wear(); }
    if (d === 'none') { (SL[tab] || [tab]).forEach(s => delete S.o[s]); trying = null; wear(); }
    if (d === 'col') { S.o.c = { ...S.o.c, [x]: y }; still(); }
    if (d === 'mix') { for (const s of ['hat', 'top', 'bottom', 'shoes', 'back', 'eyes']) { const l = Object.values(IT).filter(i => i.s === s && own(i.id)).map(i => i.id); if (['hat', 'back', 'eyes'].includes(s)) l.push('', ''); const p = l[floor(Math.random() * l.length)]; if (p) S.o[s] = p; else delete S.o[s]; } S.o.c = { ...S.o.c, top: D.COL.kit[floor(Math.random() * 10)], bottom: D.COL.kit[floor(Math.random() * 10)] }; twirl(); wear(); }
    api.save(); rack();
  }
  const twirl = () => { if (!api.calm()) spin = 16; };
  function size(w, h) { W = w; H = h; P = H > W; if (!cv) return; dpr = min(2, api.dpr()); cv.width = round(W * dpr); cv.height = round(H * dpr); paint(); }
  function paint() {
    if (!c || !W) return; c.setTransform(dpr, 0, 0, dpr, 0, 0); api.sky(c, W, H, dpr);
    const x = P ? W * .36 : W * .23, g = P ? H * .455 : H * .83, k = P ? min(H * .40 / 5.4, W * .13) : min(H * .82 / 5.4, W * .098), b = api.calm() ? 0 : sin(t * 1.7) * .012 * k, br = api.calm() ? 1 : 1 + .006 * sin(t * 2.3);
    HUB.bit(c, 'pod', 0, x, g + b * 2, k * .80); c.save(); c.translate(x, g + b * 2); c.scale(1, br); D.stand(c, now(), turn + (spin > 0 ? 16 - spin : 0), 0, 0, k); c.restore();
  }
  /* the pack on the dock: it shakes, then opens with a burst of stars */
  const still = () => { if (api.calm() || !last) paint(); };
  function tick(n) { if (!on) return; requestAnimationFrame(tick); const dt = min(.05, (n - last) / 1000 || 0); last = n; if (api.calm() && !drag) return; t += dt; if (spin > 0) spin = max(0, spin - dt * 26); if (!drag && turn !== want) { const d = want - turn; turn = abs(d) < .3 ? want : turn + d * min(1, dt * 6); } paint(); }
  function after(root) {
    cv = root.querySelector('#gc'); c = cv.getContext('2d'); root.querySelector('.avr').addEventListener('click', e => { const b = e.target.closest('[data-av]'); if (b && !b.disabled) act(b.dataset.av); });
    cv.onpointerdown = e => { drag = [e.clientX, turn]; try { cv.setPointerCapture(e.pointerId); } catch (x) { } }; cv.onpointermove = e => { if (drag) { turn = drag[1] - (drag[0] - e.clientX) / 26; if (api.calm()) paint(); } }; cv.onpointerup = cv.onpointercancel = () => { if (!drag) return; drag = null; turn = ((turn % 16) + 16) % 16; want = round(turn) % 16; if (want === 0 || want === 14) want = 15; if (abs(want - turn) > 8) turn += want > turn ? 16 : -16; if (api.calm()) { turn = want; paint(); } };
    rack(); size(...api.size()); Promise.all([HUB.sheet('pod'), HUB.sheet('coin'), D.ready(now(), 0)]).then(() => { paint(); requestAnimationFrame(tick); });
  }
  return { html, after, size, act, state() { rack(); }, stop() { on = false; }, get S() { return S; } };
};

/* the look of the week: one pack is in fashion, Monday to Sunday. Two of its pieces worn together win one free token, once a week */
HUB.look = (T, now = Date.now()) => {
  const D = HUB.dress, w = Math.floor((now / 864e5 + 3 + 8 / 24) / 7), k = ['explore', 'legend', 'street', 'night'][w % 4], on = Object.values(T.o).filter(v => typeof v === 'string' && D.IT[v] && (D.IT[v].p === k || D.IT[v].p === 'all') && T.owned[v] > 0).length;
  return { week: w, pack: k, need: 2, on, name: { explore: 'Sea and sky week', legend: 'Lab and legends week', street: 'Street week', night: 'After dark week' }[k], get done() { return T.look === w; }, pay() { if (T.look === w || on < 2) return false; T.look = w; T.plays++; return true; } };
};
HUB.pieces = T => Object.keys(T.owned).filter(i => T.owned[i] > 0 && HUB.dress.IT[i] && HUB.dress.IT[i].t !== 'free').length;
