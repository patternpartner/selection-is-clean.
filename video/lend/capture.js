// Lend Me Your Voice: the page renders its own song from a lent word (offline audio + every frame) for checks and the film.
// node capture.js DONOR.wav [frames]  -> out/lend/take-NAME/{info.json, song.wav, f%05d.jpg}   (env STILLS=t,t  CARD=1)
const {chromium} = require('playwright');
const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/lend/www');
const DONOR = process.argv[2], FRAMES = process.argv[3] === 'frames', FPS = 30, PORT = +(process.env.PORT || 8974);
const NAME = path.basename(DONOR, '.wav'), OUT = path.join(ROOT, 'out/lend', 'take-' + NAME); fs.mkdirSync(OUT, {recursive: true});
function wav(L, R, sr) {
  const n = L.length, b = Buffer.alloc(44 + n * 4);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 4, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(2, 22);
  b.writeUInt32LE(sr, 24); b.writeUInt32LE(sr * 4, 28); b.writeUInt16LE(4, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 4, 40);
  for (let i = 0; i < n; i++) { b.writeInt16LE(L[i], 44 + i * 4); b.writeInt16LE(R[i], 46 + i * 4); }
  return b;
}
(async () => {
  for (const f of ['lend-me-your-voice.html', 'voice.js']) fs.copyFileSync(path.join(__dirname, f), path.join(WWW, f === 'voice.js' ? f : 'index.html'));
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'});
  await new Promise(r => setTimeout(r, 800));
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  try {
    const pg = await br.newPage({viewport: {width: 1080, height: 1920}});
    pg.on('pageerror', e => console.error('PAGE', e.message)); pg.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
    await pg.goto(`http://127.0.0.1:${PORT}/index.html#render`);
    await pg.waitForFunction(() => window.__ready, null, {timeout: 120000});
    await pg.evaluate(() => document.fonts.ready);
    const t0 = Date.now();
    const info = await pg.evaluate(b => window.__lend(b), fs.readFileSync(DONOR).toString('base64'));
    info.buildMs = Date.now() - t0; console.log('info', JSON.stringify(info));
    fs.writeFileSync(path.join(OUT, 'info.json'), JSON.stringify(info));
    if (process.env.CARD) {
      await pg.evaluate(l => window.__card(l), JSON.parse(process.env.CARD));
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
    const n = info.len, L = new Int16Array(n), R = new Int16Array(n), step = 48000 * 20;
    for (let ch = 0; ch < 2; ch++) for (let a = 0; a < n; a += step) {
      const b64 = await pg.evaluate(([c, x, y]) => window.__chunk(c, x, y), [ch, a, Math.min(n, a + step)]);
      const buf = Buffer.from(b64, 'base64'); (ch ? R : L).set(new Int16Array(buf.buffer, buf.byteOffset, buf.length / 2), a);
    }
    fs.writeFileSync(path.join(OUT, 'song.wav'), wav(L, R, 48000)); console.log('audio', (n / 48000).toFixed(1), 's');
    if (FRAMES) {
      const nf = Math.ceil(info.end * FPS);
      for (let f = 0; f < nf; f++) {
        const file = path.join(OUT, `f${String(f).padStart(5, '0')}.jpg`); if (fs.existsSync(file)) continue;
        await pg.evaluate(t => window.__draw(t), f / FPS);
        const d = await pg.evaluate(() => document.getElementById('stage').toDataURL('image/jpeg', 0.9));
        fs.writeFileSync(file, Buffer.from(d.split(',')[1], 'base64'));
        if (f % 300 === 0) console.log('frame', f, '/', nf);
      }
    }
  } finally { await br.close(); srv.kill(); }
})();
