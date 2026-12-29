// out-744m: who allocates the running page's short-lived typed arrays. Serves the tree with engine.html replaced by ENGINE (the prelude-instrumented copy),
// takes each worker's per-minute counts on POST /alloc into OUT, and runs the field for SECS.  PROFILE=dir ENGINE=xAlloc.html SECS=360 OUT=alloc.jsonl node alloc-run.js
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const ROOT = path.resolve(__dirname, '..', '..', '..'), PORT = +(process.env.PORT || 8971), HASH = process.env.HASH || '#long', ENGINE = path.resolve(process.env.ENGINE);
const CHROME = ['/opt/pw-browsers/chromium-1194/chrome-linux/chrome','/opt/pw-browsers/chromium'].find(p=>fs.existsSync(p));
const TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' }, OUT = process.env.OUT, SECS = +(process.env.SECS || 360);
const server = http.createServer((req, res) => {
  if (req.method === 'POST' && req.url.startsWith('/alloc')) { let b = ''; req.on('data', c => b += c); req.on('end', () => { try { const o = JSON.parse(b); o.at = Date.now(); fs.appendFileSync(OUT, JSON.stringify(o) + '\n'); } catch (e) {} res.writeHead(204); res.end(); }); return; }
  const u0 = req.url.split('?')[0], u = (u0 === '/' ? '/index.html' : u0), f = u === '/engine.html' ? ENGINE : path.join(ROOT, u);
  fs.readFile(f, (e, b) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
(async () => {
  await new Promise(r => server.listen(PORT, '127.0.0.1', r));
  const ctx = await chromium.launchPersistentContext(process.env.PROFILE, { executablePath: CHROME, args: ['--no-sandbox', '--disable-dev-shm-usage'], viewport: { width: 412, height: 915 } });
  await ctx.addInitScript((k) => { try { Object.defineProperty(navigator, 'deviceMemory', { get: () => k }); } catch (_) {} }, 4);
  const page = await ctx.newPage(); const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto('http://127.0.0.1:' + PORT + '/' + HASH, { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, SECS * 1000));
  const st = await page.evaluate(() => [...document.querySelectorAll('.cell')].map(c => c.textContent.slice(0, 80)));
  console.log('page errors', errs.length, errs.slice(0, 3)); console.log('cells', JSON.stringify(st).slice(0, 400));
  await ctx.close(); server.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
