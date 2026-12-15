// If You Stay: does listener selection move the population? An imagined audience stays with a hook with probability 0.8
// when it has a trait and 0.25 when not ("rise": the hook's last note at least two steps above its first; "fall" the
// reverse), against a control audience that stays with every hook at 0.5 whatever it is. Same breeding, same draws per
// listener. If the trait's share climbs under its taste and not under the control, the page's selection carries a taste.
// node audience-test.js [listeners] [seeds]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/stay/www'); fs.mkdirSync(WWW, {recursive: true});
const N = +(process.argv[2] || 600), SEEDS = +(process.argv[3] || 3), WIN = 100;
(async () => {
  const f = path.join(WWW, 'sim.html');
  fs.writeFileSync(f, '<!doctype html><html><head><meta charset=utf-8></head><body>' + fs.readFileSync(path.join(__dirname, 'if-you-stay.html'), 'utf8') + '</body></html>');
  const br = await chromium.launch(); const pg = await br.newPage();
  pg.on('pageerror', e => console.error('PAGE', e.message));
  await pg.goto('file://' + f + '#render,simonly'); await pg.waitForFunction(() => window.__ready);
  const res = {};
  for (const taste of ['none', 'rise', 'fall']) for (let s = 1; s <= SEEDS; s++) {
    const out = await pg.evaluate(([n, t, s]) => window.__sim(n, t, s), [N, taste, 1000 + s]);
    const win = []; for (let a = 0; a < N; a += WIN) { const w = out.slice(a, a + WIN); win.push({rise: w.reduce((x, o) => x + o.rise, 0) / w.length, fall: w.reduce((x, o) => x + o.fall, 0) / w.length, kept: w.reduce((x, o) => x + o.kept, 0) / w.length, gen: Math.max(...w.map(o => o.gen)), m: w.reduce((x, o) => x + o.m, 0) / w.length}); }
    (res[taste] = res[taste] || []).push(win);
    console.log(taste.padEnd(5), 'seed', s, 'rise%', win.map(w => Math.round(100 * w.rise)).join(' '), '| fall%', win.map(w => Math.round(100 * w.fall)).join(' '), '| kept%', win.map(w => Math.round(100 * w.kept)).join(' '), '| gen', win[win.length - 1].gen, '| music', win[win.length - 1].m.toFixed(3));
  }
  fs.writeFileSync(path.join(ROOT, 'out/stay/audience.json'), JSON.stringify(res));
  // per seed, the trait's share in the last 200 listenings under its taste against the control on the same seed
  const late = (w, k) => (w[w.length - 1][k] + w[w.length - 2][k]) / 2;
  for (const [taste, k] of [['rise', 'rise'], ['fall', 'fall']]) {
    const d = res[taste].map((w, i) => late(w, k) - late(res.none[i], k));
    console.log(`${taste}: the trait under its taste minus the control, last 200 of ${N}, per seed:`, d.map(x => (x * 100).toFixed(0)).join(' '),
      `| higher on ${d.filter(x => x > 0).length} of ${d.length} | mean ${(100 * d.reduce((a, b) => a + b, 0) / d.length).toFixed(1)} points`);
  }
  await br.close();
})();
