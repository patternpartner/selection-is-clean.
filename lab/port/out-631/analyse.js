// #631: ticks T/A per pair (K last - K first), Q summed S, M summed ticks; the registered rule
const fs = require('fs'), O = __dirname;
const rd = R => { if (!fs.existsSync(O + '/' + R + '.done')) return null; const L = fs.readFileSync(O + '/' + R + '.jsonl', 'utf8').trim().split('\n').map(l => { try { return JSON.parse(l) } catch (e) { return null } }).filter(x => x && x.S !== undefined && x.K !== undefined); return L.length ? { tk: L[L.length - 1].K - L[0].K, S: L[L.length - 1].S, host: fs.readFileSync(O + '/' + R + '.host', 'utf8') } : null };
const r = {}; for (const R of ['qA1', 'qT1', 'qT2', 'qA2', 'mA1', 'mT1', 'mT2', 'mA2']) r[R] = rd(R);
const out = []; let c1 = true, done = true;
for (const [a, t] of [['qA1', 'qT1'], ['qA2', 'qT2'], ['mA1', 'mT1'], ['mA2', 'mT2']]) { if (!r[a] || !r[t]) { done = false; console.log(a, t, '-'); continue; }
  const x = r[t].tk / r[a].tk; if (a[0] === 'q' && x < 1.05) c1 = false; console.log(a, t, 'ticks', r[a].tk, r[t].tk, x.toFixed(3), 'S', (r[t].S / r[a].S).toFixed(3), 'same host', r[a].host === r[t].host); }
if (done) { const c2 = (r.qT1.S + r.qT2.S) / (r.qA1.S + r.qA2.S), c3 = (r.mT1.tk + r.mT2.tk) / (r.mA1.tk + r.mA2.tk);
  console.log('RULE c1', c1, 'c2', c2.toFixed(3), c2 >= 0.95, 'c3', c3.toFixed(3), c3 >= 0.98, (c1 && c2 >= 0.95 && c3 >= 0.98) ? 'SHIP' : 'REMOVE'); }
