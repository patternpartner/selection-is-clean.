// Is Anybody Here: a room of devices filling up, rendered from the page itself (offline audio of every device + every frame).
// node capture.js PLAN [frames]  (PLAN: devices per half-cycle, 1.1.2.2.3.4.5.6)  -> out/here/take-PLAN/{info.json, song.wav, f%05d.jpg}
const {chromium} = require('playwright');
const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/here/www');
const SOLO = process.env.SOLO || '';
const PLAN = process.argv[2] || '1.1.2.2.3.4.5.6', FRAMES = process.argv[3] === 'frames', FPS = 30, PORT = 8972;
const OUT = path.join(ROOT, 'out/here', 'take-' + PLAN); fs.mkdirSync(OUT, {recursive: true});
function wav(L, R, sr) {
  const n = L.length, b = Buffer.alloc(44 + n * 4);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 4, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22);
  b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr * 4, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 4, 40);
  for (let i = 0; i < n; i++) { b.writeInt16LE(L[i], 44 + i * 4); b.writeInt16LE(R[i], 46 + i * 4); }
  return b;
}
(async () => {
  fs.writeFileSync(path.join(WWW, 'index.html'), '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + fs.readFileSync(path.join(__dirname, 'is-anybody-here.html'), 'utf8') + '</body></html>');
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await new Promise(r => setTimeout(r, 800));
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  try {
    const pg = await br.newPage({viewport: {width: 1080, height: 1920}});
    pg.on('pageerror', e => console.error('PAGE', e.message));
    await pg.goto(`http://127.0.0.1:${PORT}/index.html#render,plan=${PLAN}`);
    await pg.waitForFunction(() => window.__ready, null, {timeout: 120000});
    const plan = await pg.evaluate(() => window.__info());
    const dur = plan.end; console.log('plan', JSON.stringify(plan));
    if (process.env.PLANONLY) return;
    if (process.env.CARD) {
      await pg.evaluate(() => window.__card());
      const d = await pg.evaluate(() => document.getElementById('stage').toDataURL('image/jpeg', 0.92));
      fs.writeFileSync(path.join(OUT, 'card.jpg'), Buffer.from(d.split(',')[1], 'base64')); return;
    }
    if (process.env.STILLS) {
      for (const t of process.env.STILLS.split(',').map(Number)) {
        await pg.evaluate(t => window.__draw(t), t);
        const d = await pg.evaluate(() => document.getElementById('stage').toDataURL('image/jpeg', 0.9));
        fs.writeFileSync(path.join(OUT, `still-${t}.jpg`), Buffer.from(d.split(',')[1], 'base64'));
      }
      return;
    }
    fs.writeFileSync(path.join(OUT, 'plan.json'), JSON.stringify(plan));
    const n = await pg.evaluate(s => window.__audio(s[0], s[1]), [dur, SOLO]);
    const L = new Int16Array(n), R = new Int16Array(n), step = 48000 * 20;
    for (let ch = 0; ch < 2; ch++) for (let a = 0; a < n; a += step) {
      const b64 = await pg.evaluate(([c, x, y]) => window.__chunk(c, x, y), [ch, a, Math.min(n, a + step)]);
      const buf = Buffer.from(b64, 'base64'); (ch ? R : L).set(new Int16Array(buf.buffer, buf.byteOffset, buf.length / 2), a);
    }
    fs.writeFileSync(path.join(OUT, SOLO ? `solo-${SOLO}.wav` : 'song.wav'), wav(L, R, 48000));
    console.log('audio', (n / 48000).toFixed(1), 's');
    if (FRAMES) {
      const nf = Math.ceil(dur * FPS), cv = await pg.$('#stage');
      for (let f = 0; f < nf; f++) {
        const file = path.join(OUT, `f${String(f).padStart(5, '0')}.jpg`);
        if (fs.existsSync(file)) continue;
        await pg.evaluate(t => window.__draw(t), f / FPS);
        const d = await pg.evaluate(() => document.getElementById('stage').toDataURL('image/jpeg', 0.9));
        fs.writeFileSync(file, Buffer.from(d.split(',')[1], 'base64'));
        if (f % 300 === 0) console.log('frame', f, '/', nf);
      }
    }
  } finally { await br.close(); srv.kill(); }
})();
