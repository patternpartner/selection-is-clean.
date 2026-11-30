// #488: WHICH CONSTRUCTIONS FIND SOMETHING NEW. Read-only (wraps taskOpN, taskBirth, taskMove, oEpoch; draws nothing; seen must equal
// digest.js's). Each register carries a provenance mask: 1 built from an INPUT word, 2 from a neighbour's word, 4 from the ground,
// 8 carried across an epoch boundary (#484 keeps registers). NAND ORs the two masks, COPY copies, INPUT sets 1, a READ sets 2 or 4.
// Every OUTPUT is tallied by its mask: outputs, new to the universe (paid or kept in the ground unpaid).   SEED=12 TASKS=1 MIND=20 TICKS=4000 node lab/port/probe-provenance.js
const fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '..', '..');
require(path.join(ROOT, 'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT, 'harness-env.js'))(globalThis);
const code = fs.readFileSync(path.join(ROOT, 'engine.html'), 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module = require('module'); const m = new Module('/tmp/prov-sim.js'); m.filename = '/tmp/prov-sim.js'; m.paths = Module._nodeModulePaths('/tmp');
m._compile(code + `
;(function(ticks){ const P = new Uint8Array(CAP * 4), outs = new Float64Array(16), news = new Float64Array(16), gnews = new Float64Array(16);
  const _op = taskOpN, _bi = taskBirth, _mv = taskMove, _ep = oEpoch;
  taskBirth = function(i){ _bi(i); P.fill(0, i * 4, i * 4 + 4); };
  taskMove = function(w, r){ _mv(w, r); for (let q = 0; q < 4; q++) P[w * 4 + q] = P[r * 4 + q]; };
  oEpoch = function(){ _ep(); if (TASK_KEEPREG) for (let q = 0; q < CAP * 4; q++) if (P[q]) P[q] |= 8; else P[q] = 0; else P.fill(0); };
  taskOpN = function(t, src, dst, i){ const kD = i * 4 + (Math.abs(dst | 0) & 3), kS = i * 4 + (Math.abs(src | 0) & 3);
    if (t === 0) { _op(t, src, dst, i); P[kD] = 1; return; }
    if (t === 1) { _op(t, src, dst, i); if (kS !== kD) P[kD] |= P[kS]; return; }
    if (t === 2) { _op(t, src, dst, i); P[kD] = P[kS]; return; }
    if (t === 3) { const g0 = tEv.gReads | 0, h0 = tEv.readHits; _op(t, src, dst, i); if ((tEv.gReads | 0) !== g0) P[kD] = 4; else if (tEv.readHits !== h0) P[kD] = 2; return; }
    const s0 = tSeenN, n0 = tEv.gNew | 0, p = P[kD]; _op(t, src, dst, i); outs[p]++; if (tSeenN !== s0) news[p]++; else if ((tEv.gNew | 0) !== n0) gnews[p]++; };
  for (let t = 1; t <= ticks; t++) { globalThis.__detMs += 5; try { loop(); } catch (e) {} }
  const name = k => (k & 1 ? 'I' : '') + (k & 2 ? 'N' : '') + (k & 4 ? 'G' : '') + (k & 8 ? '+' : '') || '0';
  let O = 0, NN = 0; for (let k = 0; k < 16; k++) { O += outs[k]; NN += news[k] + gnews[k]; }
  const rows = []; for (let k = 0; k < 16; k++) if (outs[k] > 0) rows.push({ m: name(k), outShare: +(outs[k] / O).toFixed(3), newShare: +((news[k] + gnews[k]) / NN).toFixed(3), newPerOut: +((news[k] + gnews[k]) / outs[k]).toFixed(4) });
  rows.sort((a, b) => b.newShare - a.newShare); console.log(JSON.stringify({ seen: tSeenN, outputs: O, newAll: NN, rows })); })(parseInt(process.env.TICKS || '2000', 10));`, '/tmp/prov-sim.js');
