// Is Anybody Here: do separate copies of the page agree on one clock, and does each take the right part?
// Pages talk through a stand-in room (BroadcastChannel) with a delay, jitter and clocks wrong by seconds.
// node sync-test.js [lat ms] [jitter ms]  -> prints the clock error of every device against the first, per check
const {chromium} = require('playwright');
const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/here/www'), PORT = 8971;
const LAT = +(process.argv[2] || 60), JIT = +(process.argv[3] || 40);
const sleep = ms => new Promise(r => setTimeout(r, ms));
let fails = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + fs.readFileSync(path.join(__dirname, 'is-anybody-here.html'), 'utf8') + '</body></html>');
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await sleep(800);
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  const cx = await br.newContext({viewport: {width: 390, height: 844}});
  const errs = [];
  const skews = [0, 2731, -1840, 5120, -333];
  const pages = [];
  async function open(j) {
    const pg = await cx.newPage(); pg.on('pageerror', e => errs.push(e.message));
    await pg.goto(`http://127.0.0.1:${PORT}/index.html#mock,skew=${skews[j]},lat=${LAT},jit=${JIT}`);
    await pg.waitForFunction(() => !document.getElementById('go').disabled, null, {timeout: 60000});
    pages[j] = pg; return pg;
  }
  async function states() { return Promise.all(pages.filter(Boolean).filter(p => !p.isClosed()).map(p => p.evaluate(() => window.__state()))); }
  // the song time each page believes it is, at one absolute instant
  function errors(S) {
    const T = Math.max(...S.map(s => s.origin + s.now));
    const song = s => (T - s.origin) / 1000 + s.skew + s.off;
    const L = S.find(s => s.lead);
    return S.map(s => ({i: s.i, n: s.n, lead: s.lead, errMs: L ? (song(s) - song(L)) * 1000 : NaN, rttMs: s.rtt === null ? null : s.rtt * 1000, k: s.samples}));
  }
  async function report(tag) {
    const S = await states(), E = errors(S);
    console.log(tag, E.map(e => `[i${e.i} n${e.n}${e.lead ? ' L' : ''} ${e.errMs.toFixed(1)}ms${e.rttMs !== null ? ' rtt' + e.rttMs.toFixed(0) + ' #' + e.k : ''}]`).join(' '));
    return {S, E};
  }
  try {
    console.log(`room delay ${LAT} ms + jitter up to ${JIT} ms; clocks skewed by ${skews.join(', ')} ms`);
    const a = await open(0); await a.click('#go'); await sleep(3500);
    let r = await report('one device  ');
    ok(r.S[0].lead && r.S[0].n === 1 && r.S[0].i === 0, 'alone: it holds the clock and plays the part for one');
    const ev1 = await a.evaluate(() => window.__events.map(e => e.it));
    ok(ev1.includes('v_call') && !ev1.some(x => /^v_im/.test(x)), 'alone: it sings the question and no answer');
    for (const j of [1, 2]) { const p = await open(j); await p.click('#go'); }
    await sleep(6000);
    r = await report('three       ');
    ok(r.S.every(s => s.n === 3) && new Set(r.S.map(s => s.i)).size === 3, 'three: every device counts 3 and each has its own place');
    ok(r.E.every(e => Math.abs(e.errMs) < 25), 'three: every clock within 25 ms of the first');
    for (const j of [3, 4]) { const p = await open(j); await p.click('#go'); }
    await sleep(25000);
    r = await report('five, 25 s  ');
    ok(r.S.every(s => s.n === 5), 'five: every device counts 5');
    ok(r.E.every(e => Math.abs(e.errMs) < 15), 'five: every clock within 15 ms of the first after 25 s');
    const evs = await Promise.all(pages.map(p => p.evaluate(() => window.__events.map(e => e.it))));
    ok(evs.slice(1).every(e => e.some(x => /^v_(im|ih|al)/.test(x))) && !evs[0].some(x => /^v_(im|ih|al)\d/.test(x)), 'five: the answering devices sing answers, the first does not');
    const own = evs.map(e => new Set(e.filter(x => /^(bass|kick|snare|pad)/.test(x)).map(x => x.replace(/[A-Z].*$/, ''))));
    console.log('     rhythm items per device:', own.map(s => [...s].join('+') || '-').join(' | '));
    ok(own[0].size === 0, 'five: the first device plays no rhythm part');
    // the clock's holder leaves
    await pages[0].close(); await sleep(8000);
    r = await report('leader left ');
    ok(r.S.filter(s => s.lead).length === 1 && r.S.every(s => s.n === 4), 'leader gone: one device takes the clock, the rest count 4');
    ok(r.E.every(e => Math.abs(e.errMs) < 20), 'leader gone: every clock still within 20 ms of the new holder');
    ok(errs.length === 0, 'no page errors' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
  } finally { await br.close(); srv.kill(); }
  console.log(fails ? `${fails} FAILED` : 'all ok'); process.exit(fails ? 1 : 0);
})();
