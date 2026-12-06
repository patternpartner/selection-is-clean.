// #521: TASK_ACT was REMOVED from the engine; this probe ran it at #512 and no longer changes anything. Kept as the record of how it was read.
// #512: what a gate does to a world. Every 1,000 ticks: alive, distinct functions found (seen), births, and how often a creature's
// function let it try (gateOpen / gateTry). Read-only (engine counters).   SEED=11 TASKS=1 MIND=20 TICKS=6000 [TASK_ACT=1] node lab/port/probe-act.js
const fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '..', '..');
require(path.join(ROOT, 'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT, 'harness-env.js'))(globalThis);
const code = fs.readFileSync(path.join(ROOT, 'engine.html'), 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module = require('module'); const m = new Module('/tmp/pact.js'); m.filename = '/tmp/pact.js'; m.paths = Module._nodeModulePaths('/tmp');
m._compile(code + `
;(function(ticks){ let b0 = 0, gt0 = 0, go0 = 0;
  for (let t = 1; t <= ticks; t++) { globalThis.__detMs += 5; try { loop(); } catch (e) {}
    if (t % 1000 === 0) { let al = 0; for (let i = 0; i < N; i++) if (palive[i]) al++; const b = __liveness['repl.birth'] | 0, gt = tEv.gateTry | 0, go = tEv.gateOpen | 0;
      process.stdout.write(JSON.stringify({ t, alive: al, seen: tSeenN, inputs: TASK_OPEN ? tNin : 5, births: b - b0, gateOpenShare: gt > gt0 ? +((go - go0) / (gt - gt0)).toFixed(3) : null }) + String.fromCharCode(10));
      b0 = b; gt0 = gt; go0 = go; } } })(parseInt(process.env.TICKS || '6000', 10));`, '/tmp/pact.js');
