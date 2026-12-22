// field-cpuprof.js - #623: WHERE A FIELD'S CPU GOES, by function and line, with the browser's own sampling profiler (no timers in
// the engine). #396's field-phase.js times phases with performance.now() around each call, which inflates small, hot functions
// (taskOpN runs thousands of times a tick). This attaches the DevTools profiler to every worker of the page (Target auto-attach,
// unflattened, messages through Target.sendMessageToTarget), lets the field warm up for WARM seconds, profiles SECS seconds, and
// writes self time per function and per (function, line), summed over workers.
//   OUT=x.json WARM=120 SECS=120 [ENGINE=path] [HASH=#...] [PROFILE=dir PORT=n] [INTERVAL=us] node lab/port/field-cpuprof.js
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..', '..');
const ENGINE = process.env.ENGINE ? path.resolve(process.env.ENGINE) : path.join(ROOT, 'engine.html');
const WARM = +(process.env.WARM || 120), SECS = +(process.env.SECS || 120), HASH = process.env.HASH || '', OUT = process.env.OUT || '';
const PROFILE = process.env.PROFILE || '', PORT = +(process.env.PORT || 0), INTERVAL = +(process.env.INTERVAL || 1000);
if (PROFILE) { const d = path.join(PROFILE, 'Default', 'IndexedDB'); const ports = fs.existsSync(d) ? fs.readdirSync(d).map(f => (f.match(/^http_127\.0\.0\.1_(\d+)\.indexeddb\.leveldb$/) || [])[1]).filter(Boolean).map(Number) : [];
  if (ports.length && !ports.includes(PORT)) { console.error('PROFILE holds a field saved on port ' + ports.join(',') + ', not PORT=' + PORT); process.exit(2); } }
const TYPES = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const CHROME = process.env.CHROME_PATH || ['/opt/pw-browsers/chromium'].find(p=>fs.existsSync(p));
const server = http.createServer((req, res) => { const u0 = req.url.split('?')[0], u = (u0 === '/' ? '/index.html' : u0);
  fs.readFile((u === '/engine.html') ? ENGINE : path.join(ROOT, u), (e, b) => { if (e) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(u)] || 'application/octet-stream' }); res.end(b); }); });
(async () => {
  await new Promise(r => server.listen(PORT, '127.0.0.1', r));
  const DBG = +(process.env.DBG || 9339), args = ['--no-sandbox', '--disable-dev-shm-usage', '--remote-debugging-port=' + DBG];
  const ctx = PROFILE ? await chromium.launchPersistentContext(PROFILE, { executablePath: CHROME, args, viewport: { width: 412, height: 915 } })
                      : await (await chromium.launch({ executablePath: CHROME, args })).newContext({ viewport: { width: 412, height: 915 } });
  const page = ctx.pages()[0] || await ctx.newPage();
  await page.goto('http://127.0.0.1:' + server.address().port + '/' + HASH, { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, WARM * 1000));
  const ver = await (await fetch('http://127.0.0.1:' + DBG + '/json/version')).json();
  const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0; const pend = new Map(), sess = new Map();
  const send = (sid, method, params) => new Promise(res => { const i = ++id; pend.set(i, res); const m = { id: i, method, params: params || {} }; if (sid) m.sessionId = sid; ws.send(JSON.stringify(m)); });
  ws.onmessage = ev => { const m = JSON.parse(ev.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); return; }
    if (m.method === 'Target.attachedToTarget') { const t = m.params; sess.set(t.sessionId, t.targetInfo);
      send(t.sessionId, 'Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true }); if (t.waitingForDebugger) send(t.sessionId, 'Runtime.runIfWaitingForDebugger'); } };
  await send(null, 'Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true });
  await new Promise(r => setTimeout(r, 5000));
  const W = [...sess].filter(([k, t]) => /worker/.test(t.type)).map(([sessionId, targetInfo]) => ({ sessionId, targetInfo }));
  console.error('targets', [...sess.values()].map(t => t.type).join(','), 'workers', W.length);
  for (const t of W) { await send(t.sessionId, 'Profiler.enable'); await send(t.sessionId, 'Profiler.setSamplingInterval', { interval: INTERVAL }); await send(t.sessionId, 'Profiler.start'); }
  await new Promise(r => setTimeout(r, SECS * 1000));
  const fnSelf = new Map(), lineSelf = new Map(); let total = 0, nProf = 0;
  for (const t of W) { const r = await send(t.sessionId, 'Profiler.stop'); const P = r.result && r.result.profile; if (!P) continue; nProf++;
    const byId = new Map(P.nodes.map(n => [n.id, n])), self = new Map();
    for (let i = 0; i < P.samples.length; i++) self.set(P.samples[i], (self.get(P.samples[i]) || 0) + (P.timeDeltas[i] || 0));
    for (const [nid, us] of self) { const n = byId.get(nid), f = n.callFrame.functionName || '(anon)'; total += us; fnSelf.set(f, (fnSelf.get(f) || 0) + us); }
    for (const n of P.nodes) { if (!n.positionTicks) continue; const f = n.callFrame.functionName || '(anon)'; for (const p of n.positionTicks) { const k = f + ':' + p.line; lineSelf.set(k, (lineSelf.get(k) || 0) + p.ticks); } } }
  const top = (m, k, d) => [...m].sort((a, b) => b[1] - a[1]).slice(0, k).map(([n, v]) => [n, +(v / d).toFixed(4)]);
  const lt = [...lineSelf.values()].reduce((a, b) => a + b, 0);
  const out = { warm: WARM, secs: SECS, workers: W.length, profiles: nProf, totalSec: +(total / 1e6).toFixed(1), fn: top(fnSelf, 40, total), line: top(lineSelf, 60, lt) };
  if (OUT) fs.writeFileSync(OUT, JSON.stringify(out) + '\n'); console.log(JSON.stringify({ ...out, line: out.line.slice(0, 25) }, null, 1));
  ws.close(); await ctx.close(); server.close();
})().catch(e => { console.error(String(e && e.stack || e)); process.exit(1); });
