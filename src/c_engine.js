// ---------- MOTOR ----------
const HOUR = 3600, DAYS = 86400, SEAS = 7 * DAYS, YEAR = 4 * SEAS, cl = (v, a, b) => Math.min(b, Math.max(a, v)), sum = a => a.reduce((x, y) => x + y, 0);
const rnd = (...k) => { let h = 2166136261; for (const v of k) { h = Math.imul(h ^ (v | 0), 16777619); h ^= h >>> 13; } h = Math.imul(h ^ (h >>> 16), 2246822507); h ^= h >>> 13; return ((Math.imul(h, 3266489909) ^ (h >>> 16)) >>> 0) / 4294967296; };
const nois = (s, x) => { const i = Math.floor(x), f = x - i, t = f * f * (3 - 2 * f); return rnd(s, i) * (1 - t) + rnd(s, i + 1) * t; };
const has = (g, t) => !!g.tech[t], lv = (g, b) => g.b[b] || 0, dayN = g => Math.floor(g.a / DAYS) + 1, seasonOf = a => Math.floor(a / SEAS) % 4;
function weatherAt(g, a) { // continuo: ruido suave por semilla, nunca por render
  if (a < 30 * HOUR) return a < 20 * HOUR ? "sol" : "nubes"; const x = a / DAYS, s = seasonOf(a), w = 0.65 * nois(g.seed, x * 1.1) + 0.35 * nois(g.seed + 1, x * 3), u = nois(g.seed + 2, x * 0.8);
  if (s === 3) return w > 0.5 ? "nieve" : u > 0.72 ? "niebla" : w > 0.38 ? "nubes" : "sol";
  if (s === 1) return w > 0.76 ? "tormenta" : w > 0.68 ? "lluvia" : u > 0.66 ? "calor" : w > 0.54 ? "nubes" : "sol";
  const k = s === 2 ? 0.06 : 0; return w > 0.78 - k ? "tormenta" : w > 0.6 - k ? "lluvia" : u > (s === 2 ? 0.7 : 0.82) ? "niebla" : w > 0.46 ? "nubes" : "sol";
}
function newGame(now, seed) {
  const g = { v: SCHEMA, id: "k" + now.toString(36), seed: seed ?? Math.floor(now / 1000) % 2147483, t: now, t0: now, a: 0, n: 0, r: RN.map(() => 0), p: 3, b: { cabana: 1 }, q: [], s: 1, w: {}, pol: 0, man: 0, tax: 1, doc: 0, tech: {}, rq: 0, ex: 0, tr: Array(12).fill(0), ng: NB.map(() => ({ r: 0, k: 0 })), pr: RN.map(() => 1), ev: 0, en: 9 * HOUR, f: {}, ac: [], log: [], pros: 55, rep: 0, camp: 0, wnd: 0, rel: [], ct: 0, cn: 40 * HOUR, tot: 0, off: 0 };
  g.name = KNAME[g.seed % KNAME.length]; g.r[0] = 100; g.r[1] = 60; g.r[2] = 80; g.r[3] = 30; note(g, "Tres viajeros fundan " + g.name + "."); alloc(g); return g;
}
function fix(g) { // migraciones: añadir aquí los pasos entre versiones, nunca reiniciar
  if (!g || !Array.isArray(g.r) || !g.b) return null; while (g.r.length < RN.length) { g.r.push(0); g.pr.push(1); } while (g.ng.length < NB.length) g.ng.push({ r: 0, k: 0 }); while (g.tr.length < 12) g.tr.push(0); g.off ??= 0; g.v = SCHEMA; return g;
}
const note = (g, t) => { g.log.unshift([dayN(g), t]); if (g.log.length > 40) g.log.length = 40; };
const land = g => { const k = Object.keys(LAND), o = k.map((x, i) => [rnd(g.seed, 71, i) + (x === "reino2" ? 2 : x === "reino" || x === "puerto" ? 1 : x === "aldea" || x === "fertil" ? -0.4 : 0), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]), off = g.seed % PLACE.length; return o.map((x, i) => ({ k: x, n: PLACE[(off + i * 4) % PLACE.length], ring: Math.floor(i / 4), s: [2, 3, 4][Math.floor(i / 4)], h: [5, 14, 30][Math.floor(i / 4)] * (0.8 + 0.4 * rnd(g.seed, 72, i)), c: { 2: [30, 90, 240][Math.floor(i / 4)], 3: [5, 35, 130][Math.floor(i / 4)] } })); };
const cap = (g, i) => { const c = CAP[lv(g, "almacen")] * (1 + 0.1 * g.tr.filter(x => x > 2).length); return i === 3 ? Math.max(500, c * 1.5) : i === 2 ? c * (has(g, "con") ? 1.5 : 1) : i < 2 ? c : c * 0.6; };
const housing = g => Object.keys(HOME).reduce((n, b) => n + HOME[b][lv(g, b)], 0) + sum(g.tr.map(x => x > 1 ? 5 * (x - 1) : 0));
const slotsOf = (g, id) => { const l = lv(g, id), b = B[id]; return l && b.j ? b.j0 + b.j1 * (l - 1) : 0; };
const slots = g => { const s = { a: 0, l: 0, c: 0, m: 0, b: 1 + g.s, s: 0, k: 0, i: 0, d: 0 }; for (const id in g.b) if (B[id].j) s[B[id].j] += slotsOf(g, id); return s; };
const security = g => Object.keys(SEC).reduce((n, b) => n + SEC[b] * lv(g, b), 0) * (has(g, "frt") ? 1.25 : 1) * (g.doc === 5 ? 1.25 : 1) + (g.w.d || 0) + 4;
const agro = (g, a) => { const s = seasonOf(a), w = weatherAt(g, a); return [1.1, 1.2, 1.15, 0.6][s] * (w === "lluvia" ? 1.08 : w === "tormenta" ? 0.85 : w === "calor" && !has(g, "reg") ? 0.75 : w === "nieve" ? 0.85 : 1) * (has(g, "reg") ? 1.1 : 1) * (g.doc === 1 ? 1.2 : 1); };
const outdoor = (g, a) => { const w = weatherAt(g, a); return w === "tormenta" ? 0.85 : w === "nieve" ? 0.88 : 1; };
const toolsOn = g => g.r[12] > 0.05 ? 1 + 0.15 * (has(g, "hhi") ? 2 : 1) : 1;
function mult(g, id) { // productividad de un edificio
  let k = (1 + 0.14 * (lv(g, id) - 1)) * (1 + 0.04 * lv(g, "camino")) * toolsOn(g) * (0.7 + 0.6 * g.pros / 100) * (g.r[2] <= 0 && g.r[6] <= 0 ? 0.65 : 1); const j = B[id].j;
  if (j === "a") k *= agro(g, g.a) * (id !== "establo" && has(g, "rot") ? 1.2 : 1) * (id === "granja" && has(g, "ara") ? 1.3 : 1);
  if (j === "l" || j === "c") k *= outdoor(g, g.a) * (j === "l" && has(g, "cpa") ? 1.1 : 1);
  if (id === "carpinteria" && has(g, "cpa") || (id === "mina" || id === "fundicion") && has(g, "met")) k *= 1.3;
  if (j === "s" && g.doc === 2) k *= 1.2; if (j === "k") k *= (g.doc === 3 ? 1.25 : 1) * (1 + 0.08 * lv(g, "puente"));
  return k;
}
function alloc(g) { // reparto automático según prioridad. En manual solo recorta si faltan manos o plazas
  const S = slots(g), P = Math.floor(g.p), w = {}; let left = P;
  if (g.man) { for (const j of PK) { w[j] = Math.min(g.w[j] || 0, S[j], left); left -= w[j]; } g.w = w; return; }
  const T = POL[g.pol][1], R = i => g.r[i] / cap(g, i), food = (g.r[2] + g.r[6] * 2) / cap(g, 2), need = Math.ceil(P * (food < 0.25 ? 0.5 : food < 0.55 ? 0.3 : food < 0.85 ? 0.22 : 0.1) * (seasonOf(g.a) === 3 ? 1.2 : 1));
  for (const j of PK) w[j] = 0; w.a = Math.min(S.a, need, left); left -= w.a;
  const V = { a: 0.35, l: 1.55 - 1.45 * R(0), c: 1.5 - 1.4 * R(1), m: 1.1 - Math.min(R(9), R(10)), s: 1.15, k: 1.05 - 0.8 * R(3), i: g.rq ? 1.2 : 0.05, b: g.q.length ? 0.95 : 0.02, d: 0.16 }, step = Math.max(1, Math.floor(P / 40));
  while (left > 0) { let best = null, bs = 0.01; for (const j of PK) if (w[j] < S[j]) { const s = V[j] * (T[j] || 1) / (0.6 + w[j] / S[j] * 1.6 + w[j] / P * 2); if (s > bs) { bs = s; best = j; } } if (!best) break; const n = Math.min(step, left, S[best] - w[best]); w[best] += n; left -= n; }
  g.w = w;
}
// Flujo de cada edificio por hora con la plantilla actual, sin superar entradas ni almacén
function flows(g, h) {
  const out = RN.map(() => 0), run = {}, act = {}, S = {};
  for (const id of RKEYS) { if (!lv(g, id)) continue; const [i, o] = REC[id], j = B[id].j, full = Object.keys(o).every(k => +k !== 3 && g.r[k] >= cap(g, k) - 0.01); let ok = !full; for (const k in i) if (g.r[k] + Math.max(0, out[k]) <= 0.02 && !RKEYS.some(x => lv(g, x) && x !== id && REC[x][1][k])) ok = false; if (ok) { act[id] = 1; S[j] = (S[j] || 0) + slotsOf(g, id); } }
  const v = g.r.slice();
  for (const id of RKEYS) { if (!act[id]) continue; const j = B[id].j, n = slotsOf(g, id) * Math.min(1, (g.w[j] || 0) / S[j]), m = n * mult(g, id) * h, [i, o] = REC[id]; let f = 1; if (m <= 0) continue;
    for (const k in i) f = Math.min(f, Math.max(0, v[k] - (+k === 0 ? cap(g, 0) * 0.08 : 0)) / (i[k] * m)); let room = 0; for (const k in o) room = Math.max(room, +k === 3 ? 1 : (cap(g, k) - v[k]) / (o[k] * m)); f = cl(Math.min(f, room), 0, 1);
    for (const k in i) { v[k] -= i[k] * m * f; out[k] -= i[k] * m * f; } for (const k in o) { const x = Math.min(o[k] * m * f, Math.max(0, cap(g, k) - v[k])); v[k] += x; out[k] += x; } run[id] = f; }
  const P = g.p, eat = P * 0.36 * h * (seasonOf(g.a) === 3 && has(g, "con") ? 0.85 : 1), bread = Math.min(v[6] * 2, eat * 0.6), use = (k, n) => { const x = Math.min(v[k], n); v[k] -= x; out[k] -= x; return n > 0 ? x / n : 0; };
  use(6, bread / 2); g.ate = eat ? bread / eat : 0; g.fed = use(2, eat - bread) > 0.5 || bread > eat * 0.5 ? 1 : 0; if (seasonOf(g.a) === 3) use(0, P * 0.02 * h); if (P > 12) { use(12, (P - 12) * 0.0035 * h); g.lux = [use(13, P * 0.004 * h), use(14, P * 0.002 * h), use(15, P * 0.0009 * h)]; }
  const gold = (P * [0.03, 0.06, 0.09][g.tax] * (1 + 0.08 * lv(g, "ayuntamiento")) * (has(g, "mon") ? 1.25 : 1) + 0.8 * lv(g, "palacio")) * h; v[3] += gold; out[3] += gold;
  g.tr.forEach((x, i) => { if (x > 1) { const o = cost(LAND[land(g)[i].k][1]); for (const k in o) { v[k] += o[k] * (x - 1) * h; out[k] += o[k] * (x - 1) * h; } } });
  g.ng.forEach((x, i) => { if (x.rt) { const k = RK.indexOf(NB[i][2]), n = 0.25 * g.s * h; if (v[k] > cap(g, k) * 0.12 + n) { v[k] -= n; out[k] -= n; const y = n * PRICE[k] * (0.9 + x.r / 250) + 0.5 * g.s * h; v[3] += y; out[3] += y; } else { v[3] += 0.3 * g.s * h; out[3] += 0.3 * g.s * h; } } });
  for (let k = 0; k < v.length; k++) v[k] = cl(v[k], 0, Math.max(g.r[k], cap(g, k)));
  return { v, out, run };
}
const prosTo = g => cl(38 + sum(Object.keys(PROS).map(b => PROS[b] * lv(g, b))) * 0.5 + (g.ate || 0) * 9 + sum((g.lux || [0, 0, 0]).map((x, i) => x * [6, 6, 8][i])) + cl((security(g) - g.s * 7) * 0.4, -9, 8) - [-4, 0, 9][g.tax] - (g.fed === 0 ? 18 : 0) - (g.p > housing(g) - 0.5 ? 2 : 0) + g.rel.length, 5, 100);
const buildSpeed = g => (1 + 0.14 * (g.w.b || 0)) * (has(g, "ing") ? 1.33 : 1) * (g.f.h_b ? 1.1 : 1), sciSpeed = g => (1 + 0.1 * (g.w.i || 0) + 0.08 * lv(g, "biblioteca") + 0.15 * lv(g, "academia")) * (has(g, "esc") ? 1.15 : 1) * (has(g, "edu") ? 1.25 : 1) * (g.doc === 4 ? 1.3 : 1) * (g.f.h_i ? 1.1 : 1);
function tick(g, sec) {
  const h = sec / HOUR; alloc(g); g.r = flows(g, h).v; if (g.f.h_k) g.r[3] = Math.min(cap(g, 3), g.r[3] + 0.6 * g.s * h);
  g.pros += (prosTo(g) - g.pros) * (1 - Math.exp(-0.06 * h)); const room = housing(g) - g.p;
  if (room > 0 && g.fed !== 0) g.p += Math.min(room, (0.075 + g.p * 0.0036) * g.pros / 50 * (has(g, "med") ? 1.4 : 1) * (1 + 0.06 * lv(g, "hospital")) * h);
  for (let k = 0; k < g.pr.length; k++) g.pr[k] += (1 - g.pr[k]) * (1 - Math.exp(-0.025 * h)); g.wnd = Math.max(0, g.wnd - sec);
}
function advance(g, now) { // recupera el tiempo real transcurrido, por tramos entre acontecimientos
  let d = (now - g.t) / 1000; g.t = now; if (!(d > 0)) return g; d = Math.min(d, 200 * DAYS); let guard = 0;
  while (d > 0.001 && guard++ < 9000) {
    const bs = buildSpeed(g), ss = sciSpeed(g); let s = Math.min(d, HOUR, SEAS - g.a % SEAS); if (g.q[0]) s = Math.min(s, g.q[0][2] / bs); if (g.rq) s = Math.min(s, g.rq[1] / ss); if (g.ex) s = Math.min(s, g.ex[1]); s = Math.max(s, 0.001);
    const y = seasonOf(g.a); tick(g, s); g.a += s; d -= s; if (seasonOf(g.a + 0.5) !== y) { const z = seasonOf(g.a + 0.5); note(g, ["Vuelve la primavera al valle.", "Llega el verano.", "El otoño dora los bosques.", "Caen las primeras nieves."][z]); }
    if (g.q[0] && (g.q[0][2] -= s * bs) <= 0.01) { const [id, l] = g.q.shift(); g.b[id] = l; if (l === 1 || l === 3 || l === 5) note(g, l === 1 ? B[id].n + ": obra terminada." : B[id].n + " alcanza el nivel " + l + "."); }
    if (g.rq && (g.rq[1] -= s * ss) <= 0.01) { const t = TEC.find(x => x.id === g.rq[0]); g.tech[t.id] = 1; g.rq = 0; note(g, "Se domina: " + t.n + "."); }
    if (g.ex && (g.ex[1] -= s) <= 0.01) arrive(g);
    if (g.a >= g.en) { g.en = g.a + (14 + 14 * rnd(g.seed, 5, g.en)) * HOUR; if (!evOf(g)) pickEvent(g); }
    if (g.a >= g.cn) { g.cn = g.a + (46 + 20 * rnd(g.seed, 6, g.cn)) * HOUR; if (g.s > 1) contract(g); }
    awards(g);
  }
  return g;
}
const known = (g, i) => i < 2 ? g.s > 1 : i < 4 ? g.s > 3 || land(g).some((l, k) => l.k === "reino" && g.tr[k]) : g.s > 4 || land(g).some((l, k) => l.k === "reino2" && g.tr[k]);
function contract(g) { const ks = NB.map((_, i) => i).filter(i => known(g, i)), i = ks[Math.floor(rnd(g.seed, 7, g.a) * ks.length)], pool = [0, 1, 2, 6, 8, 12, 13, 14, 15].slice(0, 3 + g.s), k = pool[Math.floor(rnd(g.seed, 8, g.a) * pool.length)], q = Math.round(cl([0, 45, 140, 420, 1200, 3000, 6000][g.s] / PRICE[k] ** 0.8, 3, cap(g, k) * 0.6)); g.ct = { i, k, q, o: Math.round(q * PRICE[k] * 1.15), id: Math.round(g.a) }; }
function arrive(g) {
  const [i] = g.ex, l = land(g)[i], poor = rnd(g.seed, 9, i, g.a) < 0.18; g.ex = 0; if (g.tr[i]) { gain(g, 3, 180 * g.s); if (g.rel.length < 8 && rnd(g.seed, 10, g.a) < 0.35) relic(g); note(g, "Una gran expedición regresa de " + l.n + "."); return; }
  g.tr[i] = 1; const m = (poor ? 0.5 : 1) * (1 + l.ring * 1.6), say = { fertil: ["A", 70], mina: ["N", 30], bosque: ["M", 90], cantera: ["P", 80], tesoro: ["O", 90], aldea: ["A", 40], mercader: ["O", 45], puerto: ["O", 40], ruinas: ["P", 40], reino: ["O", 20], reino2: ["O", 60], lugar: ["O", 15] }[l.k];
  gain(g, RK.indexOf(say[0]), say[1] * m); if (l.k === "aldea") g.p = Math.min(housing(g), g.p + 2); if (l.k === "ruinas" || l.k === "lugar" || l.k === "tesoro") relic(g); if (l.k === "lugar") g.pros = Math.min(100, g.pros + 8);
  note(g, "Descubrimos " + l.n + ": " + LAND[l.k][0].toLowerCase() + (poor ? ". Regreso difícil." : "."));
}
const gain = (g, k, n) => { g.r[k] = cl(g.r[k] + n, 0, Math.max(g.r[k], cap(g, k))); }, relic = g => { const left = RELIC.map((_, i) => i).filter(i => !g.rel.includes(i)); if (left.length) { const i = left[Math.floor(rnd(g.seed, 12, g.a) * left.length)]; g.rel.push(i); note(g, "Reliquia hallada: " + RELIC[i] + "."); } };
const okEv = (g, e) => g.s >= e[1] && g.s <= e[2] && e[4].split(" ").every(c => !c || (c[0] === "s" ? seasonOf(g.a) === +c[1] : c[0] === "+" ? g.f[c.slice(1)] : c[0] === "-" ? !g.f[c.slice(1)] : lv(g, c.slice(1)) > 0));
function pickEvent(g) { const l = evs().filter(e => okEv(g, e) && g.le !== e[0]); let x = rnd(g.seed, 13, g.a) * sum(l.map(e => e[3])); for (const e of l) if ((x -= e[3]) <= 0) { g.ev = e[0]; g.le = e[0]; return; } }
const fxOk = (g, s) => s.split(" ").every(t => { const m = t.match(/^([A-Z])-(\d+)/); return !m || g.r[RK.indexOf(m[1])] >= +m[2]; });
function fx(g, s) { for (const t of s.split(" ")) { let m; if (t === "x") relic(g); else if (t.startsWith("f:")) { if (t[2] === "h") { delete g.f.h_i; delete g.f.h_b; delete g.f.h_k; } g.f[t.slice(2)] = 1; } else if ((m = t.match(/^([A-Z])([+-]\d+)/))) { const k = RK.indexOf(m[1]); +m[2] > 0 ? gain(g, k, +m[2] * (1 + 0.35 * (g.s - 1))) : g.r[k] = Math.max(0, g.r[k] + +m[2]); } else if ((m = t.match(/^r(\d)([+-]\d+)/))) g.ng[m[1]].r = cl(g.ng[m[1]].r + +m[2], -50, 100); else if ((m = t.match(/^(pr|re|po)([+-]\d+)/))) { if (m[1] === "pr") g.pros = cl(g.pros + +m[2], 0, 100); else if (m[1] === "re") g.rep = cl(g.rep + +m[2], 0, 999); else g.p = Math.max(3, Math.min(Math.max(g.p, housing(g)), g.p + +m[2])); } } }
// ---------- obras, ciencia, comercio ----------
const topLv = (g, id) => id === "camino" ? Math.min(3, g.s - 1) : id === "puente" ? Math.min(2, g.s - 2) : id === "pozo" ? 1 : g.s > 5 ? 5 : cl(g.s - B[id].s + 2, 0, 5), queued = (g, id) => g.q.filter(q => q[0] === id).length, nextLv = (g, id) => lv(g, id) + queued(g, id) + 1;
const priceOf = (g, id, l = nextLv(g, id)) => { const b = B[id], base = id === "muralla" && l > 2 ? { 1: 330, 11: 8 } : b.k, k = (id === "muralla" && l > 2 ? 1.7 ** (l - 3) : (b.s > 4 ? 1.35 : b.s > 3 ? 1.6 : 1.8) ** (l - 1)) * (has(g, "arq") ? 0.9 : 1), o = {}; for (const r in base) o[r] = Math.round(base[r] * k); if (l > 2 && b.s < 3 && id !== "camino" && !o[8]) o[8] = Math.round(12 * 1.8 ** (l - 3)); return o; };
const hoursOf = (g, id, l = nextLv(g, id)) => B[id].h * 1.65 ** (l - 1), pay = (g, c) => { for (const k in c) g.r[k] -= c[k]; }, can = (g, c) => Object.keys(c).every(k => g.r[k] >= c[k]), qMax = g => g.s > 4 ? 5 : g.s > 2 ? 4 : 3;
const lockOf = (g, id) => { const b = B[id], l = nextLv(g, id); return b.s > g.s ? "Desde " + STAGE[b.s] : BTEC[id] && !has(g, BTEC[id]) ? "Requiere " + TEC.find(t => t.id === BTEC[id]).n : id === "torres" && lv(g, "muralla") < 3 ? "Requiere Muralla 3" : l > 5 || (id === "camino" && l > 3) || (id === "puente" && l > 2) || (id === "pozo" && l > 1) ? "Completo" : l > topLv(g, id) ? "Crece en " + STAGE[Math.min(6, g.s + 1)] : ""; };
const canBuild = (g, id) => !lockOf(g, id) && g.q.length < qMax(g) && can(g, priceOf(g, id));
function build(g, id) { if (!B[id] || !canBuild(g, id)) return false; const l = nextLv(g, id), h = hoursOf(g, id, l) * HOUR; pay(g, priceOf(g, id, l)); g.q.push([id, l, h, h]); return true; }
const tecCost = (g, t) => { const k = 1 + 0.07 * TEC.filter(x => x.b !== t.b && has(g, x.id)).length, o = {}; for (const r in t.k) o[r] = Math.round(t.k[r] * k); return o; }; // más caro cuanto más te dispersas
const tecLock = (g, t) => { const i = TEC.indexOf(t), prev = TEC[i - 1]; return has(g, t.id) ? "Dominada" : t.s > g.s ? "Desde " + STAGE[t.s] : prev && prev.b === t.b && !has(g, prev.id) ? "Tras la anterior" : ""; };
const spread = g => 0.3 - (has(g, "cnt") ? 0.06 : 0) - 0.02 * Math.min(4, lv(g, "mercado")) - (g.ng.some(x => x.pk) ? 0.04 : 0), mid = (g, k) => PRICE[k] * g.pr[k] * (k === 2 || k === 4 || k === 6 ? [1, 0.95, 0.85, 1.3][seasonOf(g.a)] : k === 0 && seasonOf(g.a) === 3 ? 1.25 : 1) * (0.88 + 0.24 * nois(g.seed + 40 + k, g.a / DAYS / 2));
const lot = (g, k) => Math.max(1, Math.round([0, 10, 20, 40, 70, 110, 160][g.s] / PRICE[k] ** 0.55)), sellP = (g, k) => Math.floor(mid(g, k) * (1 - spread(g)) * lot(g, k)), buyP = (g, k) => Math.ceil(mid(g, k) * (1 + spread(g)) * lot(g, k));
const routesMax = g => (has(g, "car") ? 1 + (lv(g, "mercado") > 2 ? 1 : 0) + (has(g, "rut") ? 1 : 0) + (lv(g, "puerto") ? 1 : 0) : 0);
const power = g => (g.wnd > 0 ? 0.4 : 1) * (g.w.d || 0) * (4 + (g.r[12] >= (g.w.d || 0) ? 2 : 0)) * (1 + (has(g, "fle") ? 0.25 : 0) + (has(g, "cab") ? 0.35 : 0) + (has(g, "tac") ? 0.3 : 0)) * (g.doc === 5 ? 1.25 : 1) + 2 * lv(g, "castillo"), foe = g => 14 * 1.42 ** g.camp, GROUND = ["Bosque", "Colina", "Llano"], TACT = [["Emboscada", [1.35, 0.95, 0.75]], ["Asedio", [0.85, 1.3, 1]], ["Carga", [0.7, 0.85, 1.4]]], fieldOf = g => Math.floor(rnd(g.seed, 21, g.camp) * 3), odds = (g, t) => cl(0.5 + (power(g) * TACT[t][1][fieldOf(g)] / foe(g) - 1) * 0.8, 0.03, 0.95);
function goals(g) { // hitos para la siguiente etapa
  const n = g.s + 1; if (n > 6) return [["Gran Faro terminado (nivel 5)", lv(g, "maravilla") > 4], ["Las 20 ciencias", Object.keys(g.tech).length > 19], ["Las 8 reliquias", g.rel.length > 7], ["Cuatro provincias", g.tr.filter(x => x > 2).length > 3], ["300 habitantes", g.p >= 300]];
  const l = [[NPOP[n] + " habitantes (hay " + Math.floor(g.p) + ")", g.p >= NPOP[n]]]; for (const x of NEED[n].split(" ")) { const [id, y] = x.split(":"), m = +y || 1; l.push([B[id].n + (m > 1 ? " " + m : ""), lv(g, id) >= m, id]); }
  if (n === 3) l.push(["Una ciencia", Object.keys(g.tech).length > 0]); if (n === 4) l.push(["Reputación 10", g.rep >= 10]); if (n === 5) l.push(["Seis ciencias", Object.keys(g.tech).length > 5]); if (n === 6) l.push(["Tres territorios", g.tr.filter(Boolean).length > 2], ["Doce ciencias", Object.keys(g.tech).length > 11]); return l;
}
const ready = g => g.s < 6 && goals(g).every(x => x[1]);
const net = g => { const f = flows({ ...g, r: g.r.slice() }, 1); return f.out; };
const AW = [["Primer molino", g => lv(g, "molino")], ["Reino autosuficiente", g => g.s > 1 && g.r[2] > cap(g, 2) * 0.9], ["Primera cosecha", g => g.r[4] > 30], ["Pan para todos", g => g.r[6] > 60], ["Primera ciencia", g => Object.keys(g.tech).length], ["Explorador", g => g.tr.some(Boolean)], ["Primera muralla", g => lv(g, "muralla")], ["Primera ruta comercial", g => g.ng.some(x => x.rt)], ["Cincuenta hogares", g => g.p >= 50], ["Cien habitantes", g => g.p >= 100], ["Doscientas almas", g => g.p >= 200], ["Arcas llenas", g => g.r[3] >= 2000], ["Potencia comercial", g => g.ng.filter(x => x.rt).length > 2], ["Aliado fiel", g => g.ng.some(x => x.al)], ["Capital cultural", g => lv(g, "biblioteca") && lv(g, "iglesia") > 2 && lv(g, "plaza")], ["Primer castillo", g => lv(g, "castillo")], ["Aguja en el cielo", g => lv(g, "catedral")], ["Un año de prosperidad", g => g.a > YEAR && g.pros > 65], ["Diez encargos", g => g.tot > 9], ["Cartógrafo", g => g.tr.every(Boolean)], ["Primera victoria", g => g.camp > 0], ["Paz larga", g => g.a > 2 * YEAR && !g.camp], ["Relicario", g => g.rel.length > 7], ["Sabiduría plena", g => Object.keys(g.tech).length > 19], ["Imperio", g => g.s > 5], ["Luz del mundo", g => lv(g, "maravilla") > 4]];
function awards(g) { if (g.ac.length < AW.length) AW.forEach((a, i) => { if (!g.ac.includes(i) && a[1](g)) { g.ac.push(i); note(g, "Logro: " + a[0] + "."); } }); }
const title = g => g.s > 5 ? "Majestad imperial" : g.s > 4 ? "Rey de " + g.name : g.camp > 5 ? "Mariscal del valle" : g.rep > 80 ? "Señor renombrado" : g.s > 3 ? "Regidor mayor" : g.s > 2 ? "Señor de la villa" : g.s > 1 ? "Alcalde" : "Fundador", yearN = g => Math.floor(g.a / YEAR) + 1;
function advise(g) { // consejero: la obra más útil que ya puedes pagar
  const want = goals(g).filter(x => x[2] && !x[1]).map(x => x[2]), full = housing(g) - g.p < 1.5, homes = ["casasP", "casasM", "casasA", "cabana"], l = []; if (g.r[2] < cap(g, 2) * 0.3 && net(g)[2] < 0.5) l.push("huerto", "granja", "panaderia", "molino"); if (full) l.push(...homes); l.push(...want); if (g.r.slice(0, 3).some((x, i) => x > cap(g, i) * 0.85)) l.push("almacen"); if (want.some(id => !lockOf(g, id) && Object.entries(priceOf(g, id)).some(([k, v]) => v > cap(g, k)))) l.unshift("almacen");
  l.push(...homes, "huerto", "granja", "lenador", "cantera", "mercado", "carpinteria", "iglesia", "plaza", "herreria", "mina", "fundicion", "panaderia", "molino", "gremios", "taller", "telar", "establo", "maravilla", "monumento", "palacio", "castillo", "catedral"); return l.find((id, i) => l.indexOf(id) === i && !queued(g, id) && canBuild(g, id)) || null;
}
