// phone-default-test.js — #604: a phone opening the bare link gets #long (2 universes and the collective, no layer, inputs capped at 8).
// Four pages, a few seconds each: a phone with no hash, a desktop with no hash, a phone with #full, a phone with #layers=0.
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = __dirname, TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
let pass = 0, fail = 0; const ck = (n, ok, d) => { (ok ? pass++ : fail++); console.log('  ' + (ok ? 'ok  ' : 'FAIL') + '  ' + n + (d !== undefined ? ('   ' + d) : '')); };
const server = http.createServer((req, res) => { const u = req.url.split('?')[0], f = u === '/' ? '/index.html' : u;
  fs.readFile(path.join(ROOT, f), (e, b) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(b); }); });
const PHONE = { viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2.625 };
const DESK = { viewport: { width: 1280, height: 800 } };
(async () => {
  await new Promise(r => server.listen(0, r)); const port = server.address().port;
  const browser = await chromium.launch({ args: ['--no-sandbox', '--disable-dev-shm-usage'] });
  const look = async (opts, hash, mem) => { const ctx = await browser.newContext(opts);
    if (mem !== undefined) await ctx.addInitScript(k => { try { Object.defineProperty(navigator, 'deviceMemory', { get: () => k }); } catch (_) {} }, mem);
    const page = await ctx.newPage(); await page.goto('http://127.0.0.1:' + port + '/index.html' + hash); await page.waitForTimeout(4000);
    const r = await page.evaluate(() => { const fr = [...document.querySelectorAll('iframe')].map(f => f.getAttribute('src') || '');
      const u = fr.filter(s => s.indexOf('universe.html') >= 0); return { n: u.length, nmax8: u.filter(s => /knob=TASK_NMAX:8/.test(s)).length, deep: document.querySelectorAll('#below .deep').length }; });
    await ctx.close(); return r; };
  let r = await look(PHONE, '', 4); ck('a phone with no hash gets #long: three universes, each capped at 8 inputs, nothing underneath', r.n === 3 && r.nmax8 === 3 && r.deep === 0, JSON.stringify(r));
  r = await look(PHONE, ''); ck('so does a phone that reports no memory (an iPhone)', r.n === 3 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(DESK, '', 8); ck('a desktop with no hash gets the full field, organisms on its face (#765: the last row of the surface capped at 8 inputs, none underneath)', r.n > 18 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(DESK, '#noface', 8); ck('#noface: the full field with none capped', r.n > 18 && r.nmax8 === 0, JSON.stringify(r));
  r = await look(DESK, '', 2); ck('a desktop reporting under 4 GB gets #long too', r.n === 3 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(PHONE, '#full', 4); ck('#full on a phone is the bare default (eighteen at 4 GB, a row capped)', r.n > 9 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(PHONE, '#layers=0', 4); ck('any hash on a phone is taken as written (#layers=0: nine, none capped)', r.n >= 9 && r.n < 12 && r.nmax8 === 0 && r.deep === 0, JSON.stringify(r));
  await browser.close(); server.close(); console.log((fail ? 'FAIL ' : 'ok ') + pass + '/' + fail); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
