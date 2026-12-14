// The live page as a listener gets it: click Play, let it run past one hook, check it plays, draws and writes the next hook in time.
const {chromium} = require('playwright'); const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/again/www'), PORT = 8790, SECS = +(process.argv[2] || 70);
(async () => {
  fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + fs.readFileSync(path.join(__dirname, 'never-again.html'), 'utf8') + '</body></html>');
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await new Promise(r => setTimeout(r, 800));
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  let fails = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) fails++; };
  try {
    for (const vp of [{width: 390, height: 844}, {width: 1280, height: 800}]) {
      const pg = await br.newPage({viewport: vp}); const errs = [];
      pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await pg.goto(`http://127.0.0.1:${PORT}/index.html`);
      await pg.waitForFunction(() => !document.getElementById('go').disabled, null, {timeout: 60000});
      await pg.screenshot({path: path.join(ROOT, 'out/again', `live-gate-${vp.width}.png`)});
      const sw = await pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth);
      ok(sw, `${vp.width}px: no sideways scroll`);
      await pg.click('#go');
      await pg.waitForFunction(() => document.getElementById('gate').hidden, null, {timeout: 20000});
      ok(true, `${vp.width}px: Play starts the song`);
      if (vp.width === 1280) {
        await pg.waitForTimeout(SECS * 1000);
        const hooks = await pg.evaluate(() => JSON.parse(localStorage.getItem('nhta-archive') || '[]').length);
        ok(hooks >= 2, `after ${SECS} s: ${hooks} hooks written (the next one is ready before the first ends)`);
        await pg.screenshot({path: path.join(ROOT, 'out/again', 'live-playing.png')});
        await pg.click('#stop');
        ok(await pg.evaluate(() => !document.getElementById('gate').hidden), 'Stop returns to the gate');
        const txt = await pg.textContent('#load'); console.log('     ', txt);
      } else {
        await pg.waitForTimeout(12000); await pg.screenshot({path: path.join(ROOT, 'out/again', 'live-phone.png')});
      }
      ok(errs.length === 0, `${vp.width}px: no page errors ${errs.slice(0, 3).join(' | ')}`);
      await pg.close();
    }
  } finally { await br.close(); srv.kill(); }
  console.log(fails ? `${fails} FAILED` : 'all ok'); process.exit(fails ? 1 : 0);
})();
