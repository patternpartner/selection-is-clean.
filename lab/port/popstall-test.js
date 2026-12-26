// popstall-test.js - #723: A STALLED PAGE MUST NOT DELETE A STORED POPULATION. One universe; every 'pending' message from its worker reaches
// the page STALL ms late, which is what a page held up between the two messages of a save looks like. After each save the stored
// record must still be there.   SECS=290 STALL=900 [SHELL_FILE=..] [WORKER_FILE=..] node lab/port/popstall-test.js
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = process.env.ROOT || path.resolve(__dirname, '..', '..'), F = (v, d) => process.env[v] ? path.resolve(process.env[v]) : path.join(ROOT, d), SHELL = F('SHELL_FILE', 'universe.html'), WORKER = F('WORKER_FILE', 'sim.worker.js');
const SECS = +(process.env.SECS || 290), STALL = +(process.env.STALL || 900), TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const server = http.createServer((req, res) => { const u = req.url.split('?')[0]; fs.readFile(u === '/universe.html' ? SHELL : u === '/sim.worker.js' ? WORKER : path.join(ROOT, u), (e, b) => { if (e) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--disable-dev-shm-usage'] });
  const page = await (await browser.newContext({ viewport: { width: 640, height: 480 } })).newPage();
  await page.addInitScript(STALL => { const W = window.Worker, d = Object.getOwnPropertyDescriptor(W.prototype, 'onmessage'); window.__stalled = 0; window.__landed = 0;
    Object.defineProperty(W.prototype, 'onmessage', { configurable: true, get() { return d.get.call(this); }, set(f) { d.set.call(this, function (e) { const m = e.data; if (m && m.type === 'pop' && m.landed) window.__landed++; if (m && m.type === 'pop' && m.pending) { window.__stalled++; setTimeout(() => f.call(this, e), STALL); } else f.call(this, e); }); } }); }, STALL);
  await page.goto('http://127.0.0.1:' + server.address().port + '/universe.html?slot=t1#cleanart', { waitUntil: 'load' });
  const out = await page.evaluate(async SECS => { const has = () => new Promise(res => { const r = indexedDB.open('selection_pop', 1); r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (e) {} }; r.onsuccess = () => { const q = r.result.transaction('pop', 'readonly').objectStore('pop').get('pop_t1'); q.onsuccess = () => { r.result.close(); res(!!q.result); }; }; r.onerror = () => res(null); });
    let was = false, stored = 0, lost = 0, seen = 0; const t0 = performance.now(); while (performance.now() - t0 < SECS * 1000) { const h = await has(); if (h && !was) stored++; if (!h && was) lost++; was = h; await new Promise(r => setTimeout(r, 30)); } return { saves: window.__landed, stalled: window.__stalled, stored, lost, there: was, genome: !!localStorage.getItem('selection_t1') }; }, SECS);
  await browser.close(); server.close(); const ok = out.saves > 0 && out.stalled > 0 && out.lost === 0 && out.there && out.genome;
  console.log(JSON.stringify(out)); console.log((ok ? 'PASS' : 'FAIL') + '  the stored population survives a page that stalls ' + STALL + ' ms inside a save'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e && e.stack || e)); process.exit(1); });
