// #510: NOVELTY OR INNOVATION? (Bedau's question at the TASKS rung.) A function counts as new the moment it is first paid. This asks
// whether new functions go on to MATTER: for each 1,000-tick cohort (functions first paid in that window), how many are paid at least
// ESTAB times in some later window ("established"), and what share of every window's payments goes to functions born in the last
// RECENT windows (turnover). If late cohorts establish as many functions as early ones and recent functions keep taking the payments,
// the world innovates; if usage stays with the old functions while new ones flicker once and vanish, it only produces novelty.
// Read-only: the engine's own __taskOnPay hook, Maps in the probe, nothing drawn (seen must equal digest.js's on the same seed).
//   SEED=11 TASKS=1 MIND=20 TICKS=8000 [ESTAB=50] [RECENT=2] node lab/port/probe-activity.js
const fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '..', '..');
require(path.join(ROOT, 'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT, 'harness-env.js'))(globalThis);
const code = fs.readFileSync(path.join(ROOT, 'engine.html'), 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module = require('module'); const m = new Module('/tmp/act-sim.js'); m.filename = '/tmp/act-sim.js'; m.paths = Module._nodeModulePaths('/tmp');
m._compile(code + `
;(function(ticks){ const T0 = Date.now(), W = 1000, ESTAB = +(process.env.ESTAB || 50), RECENT = +(process.env.RECENT || 2);
  const born = new Map();   // key -> birth window
  let win = 0, cur = new Map();   // payments per key in the current window
  const winPay = [], estab = new Map();   // cohort -> set of established keys
  const recentShare = [], cohortSize = [];
  __taskOnPay = (i, T, kD) => { const k = tKey[T] >>> 0; if (!born.has(k)) { born.set(k, win); cohortSize[win] = (cohortSize[win] | 0) + 1; } cur.set(k, (cur.get(k) | 0) + 1); };
  const close = () => { let tot = 0, rec = 0, oldTop = 0;
    for (const [k, n] of cur) { tot += n; const b = born.get(k); if (win - b < RECENT) rec += n;
      if (n >= ESTAB && b < win) { let s = estab.get(b); if (!s) estab.set(b, s = new Set()); s.add(k); } }
    recentShare[win] = tot ? rec / tot : 0; winPay[win] = tot;
    process.stderr.write(JSON.stringify({ w: win, secs: Math.round((Date.now() - T0) / 1000), seen: tSeenN, inputs: TASK_OPEN ? tNin : 5, born: cohortSize[win] | 0, pays: tot, shareRecent: +recentShare[win].toFixed(3) }) + String.fromCharCode(10));   // #511: progress, so a cut run leaves its windows
    cur = new Map(); win++; };
  for (let t = 1; t <= ticks; t++) { globalThis.__detMs += 5; try { loop(); } catch (e) {} if (t % W === 0) close(); }
  const rows = []; for (let w = 0; w < win; w++) rows.push({ w, born: cohortSize[w] | 0, establishedLater: estab.get(w) ? estab.get(w).size : 0, paymentsInWindow: winPay[w], shareRecent: +recentShare[w].toFixed(3) });
  console.log(JSON.stringify({ seed: process.env.SEED, seen: tSeenN, inputs: TASK_OPEN ? tNin : 5, openedAt: TASK_OPEN ? oOpenAt.slice() : [], ESTAB, RECENT, rows }));
})(parseInt(process.env.TICKS || '8000', 10));`, '/tmp/act-sim.js');
