// #513: what the game does. Every 1,000 ticks: alive, seen (new functions), cooperation rate, the number of distinct strategies the
// living play (a strategy = the 16-entry table of a creature's word over its four history inputs), the leading strategy's share, the
// overlap of this window's ten leading strategies with the last window's (turnover), and the mean number of history inputs strategies
// depend on (memory). Read-only (no draws; reads oL and oRowInv).   SEED=11 TASKS=1 MIND=20 TICKS=6000 TASK_GAME=50 node lab/port/probe-game.js
const fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '..', '..');
require(path.join(ROOT, 'harness-env.js')).applyKnobs(globalThis); require(path.join(ROOT, 'harness-env.js'))(globalThis);
const code = fs.readFileSync(path.join(ROOT, 'engine.html'), 'utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const Module = require('module'); const m = new Module('/tmp/pgame.js'); m.filename = '/tmp/pgame.js'; m.paths = Module._nodeModulePaths('/tmp');
m._compile(code + `
;(function(ticks){ let prevTop = new Set(), mv0 = 0, cc0 = 0, errs = 0;
  const strat = i => { if (TASK_GAMEH) return gStrat[i]; if (tLastE[i] < 0 || !oRowInv) return -1; let s = 0; for (let h = 0; h < 16; h++) { const k = ((h&1)<<4)|(((h>>1)&1)<<3)|(((h>>2)&1)<<2)|(((h>>3)&1)<<1), q = oRowInv[k]; if ((oL[i*OWM+(q>>>5)]>>>(q&31))&1) s |= 1 << h; } return s; };
  const mem = s => { let d = 0; for (let b = 0; b < 4; b++) { let dep = false; for (let h = 0; h < 16; h++) if (((s >> h) & 1) !== ((s >> (h ^ (1 << b))) & 1)) { dep = true; break; } if (dep) d++; } return d; };
  for (let t = 1; t <= ticks; t++) { globalThis.__detMs += 5; try { loop(); } catch (e) { if (errs++ < 2) process.stderr.write(String(e && e.stack || e).slice(0, 300) + String.fromCharCode(10)); }
    if (t % 1000 === 0) { let al = 0; const cnt = new Map(); let msum = 0, mn = 0;
      for (let i = 0; i < N; i++) if (palive[i]) { al++; const s = strat(i); if (s >= 0) { cnt.set(s, (cnt.get(s) | 0) + 1); msum += mem(s); mn++; } }
      const top = [...cnt].sort((a, b) => b[1] - a[1]).slice(0, 10), topSet = new Set(top.map(x => x[0])); let keep = 0; for (const s of topSet) if (prevTop.has(s)) keep++;
      const mv = tEv.gameMoves | 0, cc = tEv.gameCoop | 0;
      process.stdout.write(JSON.stringify({ t, alive: al, seen: tSeenN, inputs: TASK_OPEN ? tNin : 5, coop: mv > mv0 ? +((cc - cc0) / (mv - mv0)).toFixed(3) : null, strategies: cnt.size,
        topShare: mn ? +(top[0][1] / mn).toFixed(3) : 0, top: top.slice(0, 3).map(x => x[0].toString(16) + ':' + x[1]).join(' '), topKept: keep, memory: mn ? +(msum / mn).toFixed(2) : 0, errs }) + String.fromCharCode(10));
      prevTop = topSet; mv0 = mv; cc0 = cc; } } })(parseInt(process.env.TICKS || '6000', 10));`, '/tmp/pgame.js');
