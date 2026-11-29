// #487: WHAT THE 80% OF PAYMENTS THAT ARE NOT NEW ARE. Read-only (the engine's __taskOnPay hook, taskBirth/taskMove wrapped to follow
// creatures across compaction; nothing drawn; the totals must equal digest.js's on the same seed). Each payment is one of:
//   new      - the function was never paid in this universe before
//   own      - this creature was already paid for this function earlier in its life
//   others   - known, but this creature had never been paid for it
// and, for repeats, how many payments ago (universe-wide) the function was last paid.   SEED=12 TASKS=1 MIND=20 TICKS=4000 node lab/port/probe-repeats.js
const fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '..', '..');
require(path.join(ROOT, 'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT, 'harness-env.js'))(globalThis);
const code = fs.readFileSync(path.join(ROOT, 'engine.html'), 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module = require('module'); const m = new Module('/tmp/rep-sim.js'); m.filename = '/tmp/rep-sim.js'; m.paths = Module._nodeModulePaths('/tmp');
m._compile(code + `
;(function(ticks){ const last = new Map(); let n = 0; const mine = new Array(CAP).fill(null); const c = { new: 0, own: 0, others: 0 }, gap = { lt1k: 0, lt100k: 0, older: 0 };
  const _bi = taskBirth, _mv = taskMove; taskBirth = function(i){ _bi(i); mine[i] = null; }; taskMove = function(w, r){ _mv(w, r); mine[w] = mine[r]; mine[r] = null; };
  __taskOnPay = (i, T) => { n++; const F = tKey[T] >>> 0; const L = last.get(F);
    if (L === undefined) c.new++; else { if (mine[i] && mine[i].has(F)) c.own++; else c.others++; const g = n - L; if (g < 1000) gap.lt1k++; else if (g < 100000) gap.lt100k++; else gap.older++; }
    last.set(F, n); (mine[i] || (mine[i] = new Set())).add(F); };
  for (let t = 1; t <= ticks; t++) { globalThis.__detMs += 5; try { loop(); } catch (e) {} }
  const tot = c.new + c.own + c.others, rep = c.own + c.others;
  console.log(JSON.stringify({ seen: tSeenN, payments: tot, shares: { new: +(c.new / tot).toFixed(3), own: +(c.own / tot).toFixed(3), others: +(c.others / tot).toFixed(3) },
    repeatGap: { under1k: +(gap.lt1k / rep).toFixed(3), under100k: +(gap.lt100k / rep).toFixed(3), older: +(gap.older / rep).toFixed(3) } })); })(parseInt(process.env.TICKS || '2000', 10));`, '/tmp/rep-sim.js');
