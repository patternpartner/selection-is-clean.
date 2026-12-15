// The live page as a listener gets it: Play, skip the first hook after it starts singing, stay with the second past thirty
// seconds, and check the third is bred from the second. Then Stop. At a phone width and a desktop width; no page errors.
const {chromium} = require('playwright'); const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/stay/www'), PORT = 8791;
(async () => {
  fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + fs.readFileSync(path.join(__dirname, 'if-you-stay.html'), 'utf8') + '</body></html>');
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await new Promise(r => setTimeout(r, 800));
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  let fails = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) fails++; };
  const recs = pg => pg.evaluate(() => JSON.parse(localStorage.getItem('ifyoustay-hooks') || '[]'));
  try {
    for (const vp of [{width: 390, height: 844}, {width: 1280, height: 800}]) {
      const pg = await br.newPage({viewport: vp}); const errs = [];
      pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await pg.goto(`http://127.0.0.1:${PORT}/index.html`);
      await pg.waitForFunction(() => !document.getElementById('go').disabled, null, {timeout: 60000});
      await pg.screenshot({path: path.join(ROOT, 'out/stay', `live-gate-${vp.width}.png`)});
      ok(await pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${vp.width}px: no sideways scroll`);
      await pg.click('#go');
      await pg.waitForFunction(() => document.getElementById('gate').hidden, null, {timeout: 20000});
      ok(true, `${vp.width}px: Play starts the song`);
      if (vp.width === 390) { await pg.waitForTimeout(24000); await pg.screenshot({path: path.join(ROOT, 'out/stay', 'live-phone.png')}); }
      else {
        await pg.waitForTimeout(23000);                      // the first hook's chorus starts at 17.4 s
        let r = await recs(pg);
        ok(r.length === 1 && r[0].k === 0, `the first hook is counted once it sings, not yet kept (${r.length} recorded)`);
        await pg.click('#skip');
        await pg.waitForTimeout(900); await pg.screenshot({path: path.join(ROOT, 'out/stay', 'live-skipped.png')});
        await pg.waitForTimeout(13000);                       // the next hook: 1.6 s gap, 8.6 s of breeding, then it sings
        r = await recs(pg);
        ok(r.length === 2 && r[0].k === 0 && r[1].k === 0, 'skipped: the first hook stays dead, the second is singing');
        await pg.waitForTimeout(31000);
        r = await recs(pg);
        ok(r.length === 2 && r[1].k === 1, 'stayed thirty seconds: the second hook is kept');
        await pg.screenshot({path: path.join(ROOT, 'out/stay', 'live-kept.png')});
        await pg.waitForTimeout(20000);
        r = await recs(pg);
        ok(r.length === 3 && (r[2].a === r[1].id || (r[2].n === 0)), `the third is a child of the kept one (parents ${r[2] && r[2].a} ${r[2] && r[2].b}, gen ${r[2] && r[2].n}) or an outsider`);
        ok(await pg.evaluate(() => document.getElementById('skip').textContent === 'Skip'), 'the button says Skip while a hook can still die');
        await pg.click('#stop');
        ok(await pg.evaluate(() => !document.getElementById('gate').hidden), 'Stop returns to the gate');
        console.log('     ', await pg.textContent('#load'));
      }
      ok(errs.length === 0, `${vp.width}px: no page errors ${errs.slice(0, 3).join(' | ')}`);
      await pg.close();
    }
  } finally { await br.close(); srv.kill(); }
  console.log(fails ? `${fails} FAILED` : 'all ok'); process.exit(fails ? 1 : 0);
})();
