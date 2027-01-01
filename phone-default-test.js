// phone-default-test.js — #604: a phone opening the bare link gets #long (2 universes and the collective, no layer, inputs capped at 8).
// Four pages, a few seconds each: a phone with no hash, a desktop with no hash, a phone with #full, a phone with #layers=0.
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = process.env.DIR ? path.resolve(process.env.DIR) : __dirname, TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
let kept = null, pass = 0, fail = 0; const ck = (n, ok, d) => { (ok ? pass++ : fail++); console.log('  ' + (ok ? 'ok  ' : 'FAIL') + '  ' + n + (d !== undefined ? ('   ' + d) : '')); };
const server = http.createServer((req, res) => { const u = req.url.split('?')[0], f = u === '/' ? '/index.html' : u; if (u === '/zzkeep') { kept = +req.url.split('?')[1]; res.end(); return; }
  if (u === '/engine.html') { const t = fs.readFileSync(path.join(ROOT, f), 'utf8'), i = t.lastIndexOf('</script>'); res.writeHead(200, { 'Content-Type': 'text/html' }); res.end(t.slice(0, i) + ';try{self.fetch(self.location.origin+"/zzkeep?"+ASK_KEEP).catch(()=>0);}catch(e){}' + t.slice(i)); return; }   // #905: the engine says how long a circuit may grow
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
      const u = fr.filter(s => s.indexOf('universe.html') >= 0); return { n: u.length, nmax8: u.filter(s => /knob=TASK_NMAX:8/.test(s)).length, deep: document.querySelectorAll('#below .deep').length, loom: document.querySelectorAll('#loom').length }; });
    await ctx.close(); return r; };
  let r = await look(PHONE, '', 4); ck('a phone with no hash gets #long: three universes, each capped at 8 inputs, nothing underneath', r.n === 3 && r.nmax8 === 3 && r.deep === 0, JSON.stringify(r));
  r = await look(PHONE, ''); ck('so does a phone that reports no memory (an iPhone)', r.n === 3 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(DESK, '', 8); ck('a desktop with no hash gets the full field, organisms on its face (#765: the last row of the surface capped at 8 inputs, none underneath)', r.n > 18 && r.nmax8 === 3 && r.loom === 0, JSON.stringify(r));
  r = await look(DESK, '#noface', 8); ck('#noface: the full field with none capped', r.n > 18 && r.nmax8 === 0, JSON.stringify(r));
  r = await look(DESK, '', 2); ck('a desktop reporting under 4 GB gets #long too', r.n === 3 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(PHONE, '#full', 4); ck('#full on a phone is the bare default (eighteen at 4 GB, a row capped)', r.n > 9 && r.nmax8 === 3, JSON.stringify(r));
  r = await look(PHONE, '#layers=0', 4); ck('any hash on a phone is taken as written (#layers=0: nine, none capped)', r.n >= 9 && r.n < 12 && r.nmax8 === 0 && r.deep === 0, JSON.stringify(r));
  // #905: how long a circuit may grow reaches the engine: 100,000 instructions on a phone below 8 GB or that says nothing, 400,000 on one of 8 and on a computer of 4
  for (const [n, o, m, w, h] of [['a phone that reports 4 GB', PHONE, 4, 100000], ['an iPhone', PHONE, undefined, 100000], ['a phone that reports 8 GB', PHONE, 8, 400000], ['a computer of 4 GB', DESK, 4, 400000], ['a phone asked for #mem=4', PHONE, 4, 400000, ',mem=4'], ['a computer asked for #mem=2', DESK, 8, 100000, ',mem=2']]) { const ctx = await browser.newContext(o);
    await ctx.addInitScript(k => { try { Object.defineProperty(navigator, 'deviceMemory', { get: () => k || undefined }); } catch (_) {} }, m || 0);
    const page = await ctx.newPage(); await page.goto('http://127.0.0.1:' + port + '/index.html#long' + (h || '')); kept = null; for (let k = 0; k < 30 && kept === null; k++) await page.waitForTimeout(500); const v = kept;
    ck(n + ': circuits of ' + w, v === w, String(v)); await ctx.close(); }
  // #772: the empty quarter of the phone's field shows what a skill was made from; a full field has no empty place and no such picture
  { const ctx = await browser.newContext(PHONE), page = await ctx.newPage(); await page.goto('http://127.0.0.1:' + port + '/index.html#long'); let v = null;
    for (let k = 0; k < 45; k++) { await page.waitForTimeout(2000); v = await page.evaluate(() => { const b = document.getElementById('loom'); if (!b) return null; const c = b.firstChild, o = { shown: +b.dataset.shown || 0, err: b.dataset.err || '', w: c.width, colours: 0 }; if (o.shown && c.width > 60) { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, s = new Set(); for (let q = 0; q < d.length; q += 4004) s.add(d[q] + ',' + d[q + 1] + ',' + d[q + 2]); o.colours = s.size; } return o; }); if (v && (v.err || v.colours > 4)) break; }
    ck('a phone\'s empty quarter shows what a skill was made from', !!v && v.shown > 0 && !v.err && v.colours > 4, JSON.stringify(v)); await ctx.close(); }
  await browser.close(); server.close(); console.log((fail ? 'FAIL ' : 'ok ') + pass + '/' + fail); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
