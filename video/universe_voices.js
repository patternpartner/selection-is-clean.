// Records the real universe (engine.html#cleanart in a browser: TASKS on) for 'The Tree, Heard' (video/drawn_song/tree.py):
// every TPF ticks, per living lineage its member count and the mean of its members' first two behaviour dimensions
// (tend[0], tend[1]); every new lineage with its parent (createLineage wrapped, no draws); and every function the world
// computes for the first time (the engine's lifetime record oLogK/oLogZ/oLogM: key, grade, inputs), read by index.
// Usage: SEED=3 TPF=3 RECORDS=3000 OUT=out/tree/seed3 node video/universe_voices.js
const { chromium } = require('playwright');
const fs = require('fs');
const SEED = +(process.env.SEED || 3), W = +(process.env.W || 540), H = +(process.env.H || 960);
const TPF = +(process.env.TPF || 3), RECORDS = +(process.env.RECORDS || 3000), OUT = process.env.OUT || 'out/tree/seed3';

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ['--no-sandbox', '--disable-dev-shm-usage'] });
  const p = await (await b.newContext({ viewport: { width: W, height: H } })).newPage();
  p.on('pageerror', (e) => console.error('pageerror', e.message));
  await p.addInitScript((seed) => {
    let s = seed >>> 0 || 1;
    Math.random = () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ t >>> 15, t | 1);
      t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    window.__raf = [];
    window.requestAnimationFrame = (cb) => { window.__raf.push(cb); return window.__raf.length; };
  }, SEED);
  await p.goto('file://' + process.cwd() + '/engine.html#cleanart', { waitUntil: 'load', timeout: 60000 });
  await p.waitForFunction(() => window.__raf.length > 0, null, { timeout: 60000 });
  const info = await p.evaluate(() => {
    window.__newLin = [];
    const C = createLineage;
    createLineage = function (par, src) { const l = C.apply(this, arguments); __newLin.push([l, par | 0, tick, src || '?']); return l; };
    window.__oSeen = (typeof oLogN !== 'undefined') ? oLogN : 0;
    window.__rec = () => {
      const agg = new Map();
      for (let i = 0; i < N; i++) {
        if (!palive[i]) continue;
        const l = pLin[i]; let a = agg.get(l);
        if (!a) { a = [0, 0, 0]; agg.set(l, a); }
        a[0]++; a[1] += tend[i * DIMS]; a[2] += tend[i * DIMS + 1];
      }
      const lin = []; for (const [l, a] of agg) lin.push([l, a[0], a[1] / a[0], a[2] / a[0]]);
      const fn = [];
      if (typeof oLogN !== 'undefined' && oLogK) { for (let q = __oSeen; q < oLogN; q++) fn.push([oLogK[q], oLogZ[q], oLogM[q]]); __oSeen = oLogN; }
      const nl = __newLin; __newLin = [];
      return { tick, lin, fn, nl };
    };
    return { TASKS: typeof TASKS_ON !== 'undefined' ? TASKS_ON : null, open: typeof oLogN !== 'undefined' && !!oLogK, N, DIMS };
  });
  console.log('world', JSON.stringify(info));
  const out = fs.createWriteStream(OUT + '/records.jsonl');
  const t0 = Date.now();
  for (let r = 0; r < RECORDS; r++) {
    const rec = await p.evaluate((n) => {
      for (let k = 0; k < n; k++) {
        const q = window.__raf; window.__raf = [];
        const seen = new Set();
        for (const f of q) { if (seen.has(f)) continue; seen.add(f); f(performance.now()); }
        lastLoopTime = performance.now() + 1e12;
      }
      return __rec();
    }, r === 0 ? 0 : TPF);
    out.write(JSON.stringify(rec) + '\n');
    if (r % 250 === 0) console.log(`rec ${r} tick ${rec.tick} lineages ${rec.lin.length} new fns ${rec.fn.length} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  await new Promise((res) => out.end(res));
  fs.writeFileSync(OUT + '/meta.json', JSON.stringify({ SEED, TPF, RECORDS, info }));
  fs.writeFileSync(OUT + '/.done', '');
  console.log('done', ((Date.now() - t0) / 1000).toFixed(0) + 's');
  await b.close();
})();
