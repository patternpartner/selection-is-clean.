// #630: stage 1 (phone gate G1) and stage 2 (long pairs: L-count, L-depth, L-open per tick). Reads only S, slot[12].zSum, slot[1], slot[10].
const fs = require('fs'), O = __dirname;
const rd = f => { try { return fs.readFileSync(O + '/' + f, 'utf8').trim().split('\n').map(l => { try { return JSON.parse(l) } catch (e) { return null } }).filter(x => x && x.S !== undefined) } catch (e) { return null } };
const last = L => L && L.length ? L[L.length - 1] : null;
const zs = r => r.slots.reduce((a, s) => a + ((s[12] && s[12].zSum) || 0), 0);
const host = f => { try { return fs.readFileSync(O + '/' + f, 'utf8').trim() } catch (e) { return null } };
const g = {}; for (const R of ['lA1', 'lK1', 'lK2', 'lA2']) { const L = fs.existsSync(O + '/' + R + '.done') ? rd(R + '.jsonl') : null; g[R] = last(L); }
if (g.lA1 && g.lK1) console.log('Q1 S', g.lA1.S, g.lK1.S, (g.lK1.S / g.lA1.S).toFixed(3), 'host same', host('lA1.host') === host('lK1.host'));
if (g.lA2 && g.lK2) console.log('Q2 S', g.lA2.S, g.lK2.S, (g.lK2.S / g.lA2.S).toFixed(3), 'host same', host('lA2.host') === host('lK2.host'));
if (g.lA1 && g.lK1 && g.lA2 && g.lK2) { const r = (g.lK1.S + g.lK2.S) / (g.lA1.S + g.lA2.S); console.log('G1', r.toFixed(3), r >= 0.95 ? 'PASS' : 'FAIL'); }
// stage 2
const firstAt = {}; let any = false; const res = {};
for (const P of ['L1', 'L2']) { const A = rd(P + '-A.jsonl'), K = rd(P + '-K.jsonl'); if (!A || !K) continue; any = true;
  const a = last(A), k = last(K); const legs = fs.readdirSync(O).filter(f => f.startsWith(P + '-A.leg') && f.endsWith('.done')).length;
  const hs = []; for (let l = 1; l <= legs; l++) hs.push(host(P + '-A.leg' + l + '.host'));
  res[P] = { legs, S: k.S / a.S, z: zs(k) / zs(a), tA: a.t, tK: k.t, ticksA: a.K, ticksK: k.K, hosts: new Set(hs).size };
  console.log(P, 'legs', legs, 'S K/A', (k.S / a.S).toFixed(3), 'zSum K/A', (zs(k) / zs(a)).toFixed(3), 'ticks', a.K, k.K, 'inputs', JSON.stringify(a.OPEN.n), JSON.stringify(k.OPEN.n), 'hosts', res[P].hosts);
  for (const [arm, L] of [['A', A], ['K', K]]) { const f = firstAt[arm] = firstAt[arm] || {}; for (const r of L) for (const s of r.slots) { const id = P + s[0]; for (let n = 6; n <= (s[10] | 0); n++) { f[n] = f[n] || {}; if (f[n][id] === undefined) f[n][id] = s[1] | 0; } } } }
if (any) { const med = v => { v = v.slice().sort((x, y) => x - y); return v.length ? v[v.length >> 1] : NaN }; let ok = true;
  for (let n = 7; n <= 12; n++) { const a = Object.values((firstAt.A || {})[n] || {}), k = Object.values((firstAt.K || {})[n] || {}); const P = Object.keys(res).length;
    const need = 14 * P; const judged = a.length >= need && k.length >= need; const r = med(k) / med(a); if (judged && r > 1.10) ok = false;
    console.log('open k=' + n, 'reached A', a.length, 'K', k.length, 'median own-ticks A', med(a), 'K', med(k), 'K/A', isFinite(r) ? r.toFixed(3) : '-', judged ? (r <= 1.10 ? 'ok' : 'FAIL') : '(not judged)'); }
  const done = ['L1', 'L2'].every(P => res[P] && res[P].legs >= 6);
  if (done) console.log('RULE L-count', ['L1', 'L2'].every(P => res[P].S >= 1.10), 'L-depth', ['L1', 'L2'].every(P => res[P].z >= 1.00), 'L-open', ok); }
