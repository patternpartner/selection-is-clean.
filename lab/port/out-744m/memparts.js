// What a running phone field's page memory is made of (engine session's question, 29 Dec): Chrome's own memory dumps (memory-infra)
// at a few times, split by allocator. PROFILE=dir PORT=8971 HASH='#long' DEVMEM=4 AT=60,180,300,480,600 OUT=x.jsonl node memparts.js
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const ROOT = path.resolve(__dirname, '..', '..', '..'), PORT = +(process.env.PORT || 8971), HASH = process.env.HASH || '#long';
const CHROME = ['/opt/pw-browsers/chromium-1194/chrome-linux/chrome','/opt/pw-browsers/chromium'].find(p=>fs.existsSync(p));
const TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const AT = (process.env.AT || '60,180,300,480,600').split(',').map(Number), OUT = process.env.OUT;
const server = http.createServer((req, res) => { const u0 = req.url.split('?')[0], u = (u0 === '/' ? '/index.html' : u0);
  fs.readFile(path.join(ROOT, u), (e, b) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
const sz = a => a && a.attrs && a.attrs.size ? parseInt(a.attrs.size.value, 16) / 1048576 : 0;
(async () => {
  await new Promise(r => server.listen(PORT, '127.0.0.1', r));
  const ctx = await chromium.launchPersistentContext(process.env.PROFILE, { executablePath: CHROME, args: ['--no-sandbox', '--disable-dev-shm-usage', '--enable-memory-infra'], viewport: { width: 412, height: 915 } });
  if (process.env.DEVMEM) await ctx.addInitScript((k) => { try { Object.defineProperty(navigator, 'deviceMemory', { get: () => k }); } catch (_) {} }, +process.env.DEVMEM);
  const page = await ctx.newPage(); const t0 = Date.now();
  await page.goto('http://127.0.0.1:' + PORT + '/' + HASH, { waitUntil: 'load' });
  const cdp = await ctx.newCDPSession(page);
  for (const at of AT) {
    while ((Date.now() - t0) / 1000 < at) await new Promise(r => setTimeout(r, 500));
    const ev = []; const onData = e => ev.push(...e.value); cdp.on('Tracing.dataCollected', onData);
    const done = new Promise(r => cdp.once('Tracing.tracingComplete', r));
    await cdp.send('Tracing.start', { traceConfig: { includedCategories: ['disabled-by-default-memory-infra'], excludedCategories: ['*'], memoryDumpConfig: { triggers: [] } }, transferMode: 'ReportEvents' });
    let ok = null; try { ok = await cdp.send('Tracing.requestMemoryDump', { deterministic: true, levelOfDetail: 'detailed' }); } catch (e) { ok = { err: String(e.message) }; }
    await cdp.send('Tracing.end'); await done; cdp.off('Tracing.dataCollected', onData);
    const procs = {};
    for (const e of ev) { if (e.ph !== 'v' || !e.args || !e.args.dumps) continue; const d = e.args.dumps, A = d.allocators || {}, P = procs[e.pid] = procs[e.pid] || { top: {}, v8: {}, rss: 0 };
      if (d.process_totals && d.process_totals.resident_set_bytes) P.rss = parseInt(d.process_totals.resident_set_bytes, 16) / 1048576;
      for (const k in A) { const parts = k.split('/');
        if (parts.length === 1) P.top[k] = +sz(A[k]).toFixed(1);
        if (parts[0] === 'v8' && parts.length === 2) P.v8[parts[1]] = +sz(A[k]).toFixed(1);
        if (parts[0] === 'partition_alloc' && parts[1] === 'partitions' && parts.length === 3) P.top['pa/' + parts[2]] = +sz(A[k]).toFixed(1);
        if (parts[0] === 'v8' && parts[1] === 'workers' && parts.length === 3) P.v8['worker ' + parts[2].slice(-6)] = +sz(A[k]).toFixed(1);
        if (parts[0] === 'v8' && parts.length === 4 && parts[3] === 'heap') P.v8['heap ' + parts[1] + '/' + parts[2]] = +sz(A[k]).toFixed(1);
        if (parts[0] === 'v8' && parts.length === 4 && parts[3] === 'malloc') P.v8['malloc ' + parts[1] + '/' + parts[2]] = +sz(A[k]).toFixed(1); } }
    // RSS and its kinds for every chromium renderer, from /proc (memory-infra gave no totals here); and each worker's wasm memory, read in the worker
    const rp = require('child_process').execSync("pgrep -f -- '--type=renderer' || true").toString().trim().split(/\s+/).filter(Boolean);
    const proc = {}; for (const p of rp) { try { const t = fs.readFileSync('/proc/' + p + '/smaps_rollup', 'utf8'); const g = k => { const m = t.match(new RegExp('^' + k + ':\\s+(\\d+)', 'm')); return m ? Math.round(+m[1] / 1024) : 0; }; proc[p] = { rss: g('Rss'), anon: g('Anonymous'), file: g('Rss') - g('Anonymous'), swap: g('Swap') }; } catch (e) {} }
    const wasm = []; for (const w of page.workers()) { try { wasm.push(await w.evaluate(() => { try { return { wasmMB: typeof askAll !== 'undefined' && askAll ? +(askAll.buffer.byteLength / 1048576).toFixed(1) : null, N: typeof N !== 'undefined' ? N : null }; } catch (e) { return 'err ' + e.message; } })); } catch (e) { wasm.push('eval ' + String(e.message).slice(0, 60)); } }
    const row = { at, proc, wasmFrames: wasm, ok: ok && (ok.success !== undefined ? ok.success : ok), events: ev.length, procs };
    fs.appendFileSync(OUT, JSON.stringify(row) + '\n'); console.log('dump at', at, 'events', ev.length, 'procs', Object.keys(procs).length);
  }
  await ctx.close(); server.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
