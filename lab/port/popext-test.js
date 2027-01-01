// popext-test.js - #796: AN EXTINCTION MUST NOT EMPTY THE STORE. One universe that saves every WALL ms; after its first save everybody is killed once (KILL=0: nobody). The stored record must be there at every look,
// and the genome beside it must count the extinction and hold a mutation rate above zero.
//   SECS=70 WALL=8000 [ENGINE_FILE=..] [WORKER_FILE=..] node lab/port/popext-test.js
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = process.env.ROOT || path.resolve(__dirname, '..', '..'), F = (v, d) => process.env[v] ? path.resolve(process.env[v]) : path.join(ROOT, d), SHELL = F('SHELL_FILE', 'universe.html'), WORKER = F('WORKER_FILE', 'sim.worker.js');
const SECS = +(process.env.SECS || 60), WALL = +(process.env.WALL || 8000), ENGINE = F('ENGINE_FILE', 'engine.html'), TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const server = http.createServer((req, res) => { const u = req.url.split('?')[0]; fs.readFile(u === '/universe.html' ? SHELL : u === '/sim.worker.js' ? WORKER : u === '/engine.html' ? ENGINE : path.join(ROOT, u), (e, b) => { if (e) { res.writeHead(404); return res.end(); }
  if (u === '/engine.html') { let t = b.toString(); const cut = 'function checkExtinction(){'; if (t.split(cut).length !== 2) throw new Error('checkExtinction has moved'); b = t.replace(cut, cut + (process.env.KILL === '0' ? '' : 'if(tick>500&&!globalThis.__px&&(__liveness["pop.saved"]|0)>0){globalThis.__px=1; for(let q=0;q<N;q++)palive[q]=0; }')).replace('<script>', '<script>globalThis.__SAVE_WALL_MS=' + WALL + ';'); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--disable-dev-shm-usage'] });
  const page = await (await browser.newContext({ viewport: { width: 640, height: 480 } })).newPage();
  await page.goto('http://127.0.0.1:' + server.address().port + '/universe.html?slot=t1#cleanart', { waitUntil: 'load' });
  const out = await page.evaluate(async SECS => { const has = () => new Promise(res => { const r = indexedDB.open('selection_pop', 1); r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (e) {} }; r.onsuccess = () => { const q = r.result.transaction('pop', 'readonly').objectStore('pop').get('pop_t1'); q.onsuccess = () => { r.result.close(); res(!!q.result); }; }; r.onerror = () => res(null); });
    let was = false, stored = 0, lost = 0, seen = 0; const t0 = performance.now(); while (performance.now() - t0 < SECS * 1000) { const h = await has(); if (h && !was) stored++; if (!h && was) lost++; was = h; await new Promise(r => setTimeout(r, 30)); } return { stored, lost, there: was, genome: localStorage.getItem('selection_t1') }; }, SECS);
  await browser.close(); server.close(); const G = JSON.parse(Buffer.from(out.genome || '', 'base64url').toString('latin1')); out.extinctions = G.x; out.rate = G.m[0]; delete out.genome; const ok = out.stored > 0 && out.lost === 0 && out.there && out.rate > 0 && (process.env.KILL === '0' || out.extinctions === 1);
  console.log(JSON.stringify(out)); console.log((ok ? 'PASS' : 'FAIL') + '  an extinction leaves a stored world'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e && e.stack || e)); process.exit(1); });
