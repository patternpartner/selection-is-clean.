// Is Anybody Here: the live page in a real browser. Alone with no room (the part for one), then two tabs in a stand-in room.
// node live-test.js  -> screenshots in out/here/live-*.png
const {chromium} = require('playwright');
const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/here/www'), OUT = path.join(ROOT, 'out/here'), PORT = 8973;
const sleep = ms => new Promise(r => setTimeout(r, ms));
let fails = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + fs.readFileSync(path.join(__dirname, 'is-anybody-here.html'), 'utf8') + '</body></html>');
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await sleep(800);
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  const errs = [];
  try {
    // alone, no room at all (as in a browser that cannot reach the others)
    const cx0 = await br.newContext({viewport: {width: 390, height: 844}});
    const a = await cx0.newPage(); a.on('pageerror', e => errs.push(e.message));
    await a.goto(`http://127.0.0.1:${PORT}/index.html`);
    await a.waitForFunction(() => !document.getElementById('go').disabled, null, {timeout: 60000});
    await a.screenshot({path: path.join(OUT, 'live-gate.png')});
    await a.click('#go'); await sleep(4000);
    ok(await a.evaluate(() => document.getElementById('gate').hidden && !document.getElementById('bar').hidden), 'alone: Play hides the gate and shows Stop');
    ok(/Only this device/.test(await a.evaluate(() => document.getElementById('status').textContent)), 'alone: the status says only this device');
    const lit = await a.evaluate(() => { const c = document.getElementById('stage'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 0; i < d.length; i += 16) if (d[i] + d[i + 1] + d[i + 2] > 200) k++; return k; });
    ok(lit > 200, 'alone: the stage draws (' + lit + ' bright samples)');
    await a.screenshot({path: path.join(OUT, 'live-alone.png')});
    await a.click('#stop'); await sleep(300);
    ok(await a.evaluate(() => !document.getElementById('gate').hidden && /part for one/.test(document.getElementById('load').textContent)), 'alone: Stop brings the gate back and says what you played');
    await cx0.close();
    // two tabs, phone and desktop sized, in a stand-in room
    const cx1 = await br.newContext();
    const p = await cx1.newPage(); await p.setViewportSize({width: 390, height: 844});
    const d = await cx1.newPage(); await d.setViewportSize({width: 1280, height: 800});
    for (const g of [p, d]) { g.on('pageerror', e => errs.push(e.message)); await g.goto(`http://127.0.0.1:${PORT}/index.html#mock,lat=40,jit=20`); await g.waitForFunction(() => !document.getElementById('go').disabled, null, {timeout: 60000}); }
    await p.click('#go'); await sleep(5000);           // it decodes the voices first
    const msg = await d.evaluate(() => document.getElementById('load').textContent);
    ok(/1 other device is playing/.test(msg), 'the second tab sees the first playing before it joins: "' + msg + '"');
    await d.click('#go'); await sleep(5000);
    const sp = await p.evaluate(() => window.__state()), sd = await d.evaluate(() => window.__state());
    ok(sp.n === 2 && sd.n === 2 && sp.i === 0 && sd.i === 1, 'two: the first is the question, the second the answer');
    ok(/answer 1/.test(await d.evaluate(() => document.getElementById('status').textContent)), 'two: the second tab is told it plays answer 1');
    // wait for the answer bars of the cycle, then shoot both
    const b = await p.evaluate(() => { const s = window.__state(); return ((s.now / 1000 + s.skew + s.off) % (64 * 60 / 84)) / (60 / 84); });
    const wait = ((8.5 - b + 64) % 64) * 60 / 84 * 1000; await sleep(Math.min(wait, 46000));
    await p.screenshot({path: path.join(OUT, 'live-two-phone.png')}); await d.screenshot({path: path.join(OUT, 'live-two-desktop.png')});
    const evd = await d.evaluate(() => window.__events.map(e => e.it));
    ok(evd.some(x => /^v_im/.test(x)), 'two: the second tab sang "I\'m here"');
    await d.click('#stop'); await sleep(2500);
    ok((await p.evaluate(() => window.__state())).n === 1, 'the second stops: the first counts one again');
    ok(errs.length === 0, 'no page errors' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
  } finally { await br.close(); srv.kill(); }
  console.log(fails ? `${fails} FAILED` : 'all ok'); process.exit(fails ? 1 : 0);
})();
