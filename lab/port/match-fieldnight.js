// #580: the registered rate line by its fallback. B's last three legs span cumulative within-leg ticks [c0, c1]; A's per-tick rate over the
// same span is A's per-leg S/ticks weighted by the ticks of each A leg inside [c0, c1]. Per-leg S and ticks from analyse-fieldnight.js.
//   node lab/port/match-fieldnight.js fn2 fn1 [L]   (L = B's last leg, default its last)
const { execFileSync } = require('child_process');
const legs = n => execFileSync('node', [__dirname + '/analyse-fieldnight.js', n]).toString().trim().split('\n').map(l => {
  const m = l.match(/^leg (\d+) .* S ([\d.]+)M ticks (\d+) /); return m ? { leg: +m[1], S: +m[2] * 1e6, t: +m[3] } : null; }).filter(Boolean);
const [B, A] = [process.argv[2] || 'fn2', process.argv[3] || 'fn1'].map(legs);
const L = +(process.argv[4] || B[B.length - 1].leg); let c = 0; const cb = B.map(x => (c += x.t, Object.assign({ c }, x)));
const w = cb.filter(x => x.leg > L - 3 && x.leg <= L), c0 = w[0].c - w[0].t, c1 = w[w.length - 1].c;
const bS = w.reduce((a, x) => a + x.S, 0), bT = w.reduce((a, x) => a + x.t, 0);
let a0 = 0, aS = 0, aT = 0; for (const x of A) { const lo = Math.max(a0, c0), hi = Math.min(a0 + x.t, c1); if (hi > lo) { aS += x.S / x.t * (hi - lo); aT += hi - lo; } a0 += x.t; }
const r = (bS / bT) / (aS / aT);
console.log('window', c0, '-', c1, 'B legs', w.map(x => x.leg).join(','), 'B per tick', Math.round(bS / bT), 'A per tick', Math.round(aS / aT), '(A ticks inside', aT + ')',
  'ratio', r.toFixed(3), '->', r >= 1 ? 'HOLDS (>= 1.00)' : r <= 0.9 ? 'COSTS (<= 0.90)' : 'INCONCLUSIVE');
