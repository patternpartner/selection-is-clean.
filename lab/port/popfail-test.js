// popfail-test.js - #770: A SAVE THAT FAILS MUST NOT DELETE THE ONE BEFORE IT. One universe that saves every WALL ms; from its second save on the engine's encoding of the population THROWS,
// as it would for want of memory on a grown page. The first stored record must still be there at the end.
//   SECS=60 WALL=8000 [ENGINE_FILE=..] [WORKER_FILE=..] node lab/port/popfail-test.js
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = process.env.ROOT || path.resolve(__dirname, '..', '..'), F = (v, d) => process.env[v] ? path.resolve(process.env[v]) : path.join(ROOT, d), SHELL = F('SHELL_FILE', 'universe.html'), WORKER = F('WORKER_FILE', 'sim.worker.js');
const SECS = +(process.env.SECS || 60), WALL = +(process.env.WALL || 8000), ENGINE = F('ENGINE_FILE', 'engine.html'), TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const server = http.createServer((req, res) => { const u = req.url.split('?')[0]; fs.readFile(u === '/universe.html' ? SHELL : u === '/sim.worker.js' ? WORKER : u === '/engine.html' ? ENGINE : path.join(ROOT, u), (e, b) => { if (e) { res.writeHead(404); return res.end(); }
  if (u === '/engine.html') { let t = b.toString(); const cut = 'function popPersist(g){ if(!__popHook)return; try{ '; if (t.split(cut).length !== 2) throw new Error('popPersist has moved'); b = t.replace(cut, cut + 'if((globalThis.__pf=(globalThis.__pf|0)+1)>1)throw new RangeError("Array buffer allocation failed"); ').replace('<script>', '<script>globalThis.__SAVE_WALL_MS=' + WALL + ';'); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--disable-dev-shm-usage'] });
  const page = await (await browser.newContext({ viewport: { width: 640, height: 480 } })).newPage();
  await page.goto('http://127.0.0.1:' + server.address().port + '/universe.html?slot=t1#cleanart', { waitUntil: 'load' });
  const out = await page.evaluate(async SECS => { const has = () => new Promise(res => { const r = indexedDB.open('selection_pop', 1); r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (e) {} }; r.onsuccess = () => { const q = r.result.transaction('pop', 'readonly').objectStore('pop').get('pop_t1'); q.onsuccess = () => { r.result.close(); res(!!q.result); }; }; r.onerror = () => res(null); });
    let was = false, stored = 0, lost = 0, seen = 0; const t0 = performance.now(); while (performance.now() - t0 < SECS * 1000) { const h = await has(); if (h && !was) stored++; if (!h && was) lost++; was = h; await new Promise(r => setTimeout(r, 30)); } return { stored, lost, there: was, genome: !!localStorage.getItem('selection_t1') }; }, SECS);
  await browser.close(); server.close(); const ok = out.stored > 0 && out.lost === 0 && out.there && out.genome;
  console.log(JSON.stringify(out)); console.log((ok ? 'PASS' : 'FAIL') + '  the stored population survives saves that throw'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e && e.stack || e)); process.exit(1); });
