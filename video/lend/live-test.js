// Lend Me Your Voice: the live page in a real browser, with a fake microphone that "says" a stand-in word.
// node live-test.js  -> ok/FAIL rows; screenshots in out/lend/live-*.png
const {chromium} = require('playwright');
const {spawn} = require('child_process'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'), WWW = path.join(ROOT, 'out/lend/www'), OUT = path.join(ROOT, 'out/lend'), PORT = 8975;
const DONOR = path.join(OUT, 'donors/sunshine-am_michael.wav'), FILE = path.join(OUT, 'donors/maybe-af_nicole.wav');
let fails = 0; const row = (ok, what, extra = '') => { console.log((ok ? 'ok   ' : 'FAIL ') + what + (extra ? '  ' + extra : '')); if (!ok) fails++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.copyFileSync(path.join(__dirname, 'lend-me-your-voice.html'), path.join(WWW, 'index.html')); fs.copyFileSync(path.join(__dirname, 'voice.js'), path.join(WWW, 'voice.js'));
  const srv = spawn('python3', ['-m', 'http.server', String(PORT), '--bind', '127.0.0.1'], {cwd: WWW, stdio: 'ignore'}); await sleep(800);
  const url = `http://127.0.0.1:${PORT}/index.html`;
  const br = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-audio-capture=' + DONOR]});
  try {
    // 1. the microphone, on a phone-sized screen
    const pg = await br.newPage({viewport: {width: 390, height: 844}});
    const errs = []; pg.on('pageerror', e => errs.push(e.message));
    await pg.goto(url); await pg.waitForFunction(() => !document.getElementById('mic').disabled, null, {timeout: 60000});
    await pg.screenshot({path: path.join(OUT, 'live-gate.png')});
    row(await pg.$eval('#mic', b => b.textContent) === 'Lend a word', 'the gate offers the microphone');
    const t0 = Date.now(); await pg.click('#mic');
    await pg.waitForFunction(() => !document.getElementById('listen').hidden, null, {timeout: 5000}); row(true, 'it listens');
    await pg.waitForFunction(() => window.__st().playing, null, {timeout: 40000});
    const st = await pg.evaluate(() => window.__st());
    row(true, 'a spoken word became a song', `${((Date.now() - t0) / 1000).toFixed(1)} s from the click (listening included); voice ${st.m0.toFixed(1)} midi, octave ${st.oc}, ${st.nvoice} voice events`);
    row(st.m0 > 40 && st.m0 < 55 && st.oc === -12, 'a low voice is sung in its own octave', `m0 ${st.m0.toFixed(1)} oc ${st.oc}`);
    const ms = await pg.evaluate(async () => { const a = []; for (let i = 0; i < 2; i++) { a.push(window.__st().t); await new Promise(r => setTimeout(r, 1000)); } return a; });
    row(ms[1] - ms[0] > 0.8 && ms[1] - ms[0] < 1.2, 'the song clock runs in real time', ms.map(v => v.toFixed(2)).join(' -> '));
    await pg.evaluate(() => new Promise(r => setTimeout(r, 4500))); await pg.screenshot({path: path.join(OUT, 'live-playing.png')});
    const tracks = await pg.evaluate(() => navigator.mediaDevices.enumerateDevices().then(() => 'n/a'));
    await pg.click('#stop'); await pg.waitForFunction(() => window.__st().end, null, {timeout: 3000});
    row(true, 'Stop goes to the end card', await pg.$eval('#etext', e => e.textContent.slice(0, 80) + '…'));
    row(await pg.$eval('#keep', b => b.hidden), 'no "keep it" where downloads are not offered (outside claude.ai)');
    await pg.screenshot({path: path.join(OUT, 'live-end.png')});
    await pg.click('#again'); await pg.waitForFunction(() => window.__st().playing, null, {timeout: 3000}); row(true, 'Play it again plays it again');
    await pg.click('#stop'); await pg.click('#other'); await pg.waitForFunction(() => window.__st().gate, null, {timeout: 3000}); row(true, 'Lend another word goes back to the gate');
    // 2. a recording, chosen as a file
    await pg.setInputFiles('#file', FILE); await pg.waitForFunction(() => window.__st().playing, null, {timeout: 30000});
    const s2 = await pg.evaluate(() => window.__st()); row(s2.oc === 0 || s2.oc === -12, 'a chosen recording became a song', `m0 ${s2.m0.toFixed(1)} oc ${s2.oc}`);
    await pg.click('#stop'); await pg.click('#other');
    // 3. the stand-in voice
    await pg.click('#stand'); await pg.waitForFunction(() => window.__st().playing, null, {timeout: 30000}); row(true, 'the stand-in voice plays');
    await pg.click('#stop'); row((await pg.$eval('#etext', e => e.textContent)).includes('stand-in'), 'the end card says the word was the stand-in');
    // 4. a file that is not audio
    await pg.click('#other'); await pg.setInputFiles('#file', {name: 'x.mp3', mimeType: 'audio/mpeg', buffer: Buffer.from('not audio at all')});
    await pg.waitForFunction(() => window.__st().msg, null, {timeout: 10000}); row(true, 'a broken file is refused in words', await pg.evaluate(() => window.__st().msg));
    // 5. a recording with no word in it (silence)
    const sil = Buffer.alloc(44 + 48000 * 2 * 2); sil.write('RIFF', 0); sil.writeUInt32LE(36 + 192000, 4); sil.write('WAVEfmt ', 8); sil.writeUInt32LE(16, 16); sil.writeUInt16LE(1, 20); sil.writeUInt16LE(1, 22); sil.writeUInt32LE(48000, 24); sil.writeUInt32LE(96000, 28); sil.writeUInt16LE(2, 32); sil.writeUInt16LE(16, 34); sil.write('data', 36); sil.writeUInt32LE(192000, 40);
    await pg.evaluate(() => { document.getElementById('msg').textContent = ''; });
    await pg.setInputFiles('#file', {name: 'quiet.wav', mimeType: 'audio/wav', buffer: sil});
    await pg.waitForFunction(() => window.__st().msg, null, {timeout: 10000}); row((await pg.evaluate(() => window.__st().msg)).includes('find a word'), 'silence is refused as "no word"', await pg.evaluate(() => window.__st().msg));
    row(errs.length === 0, 'no page errors', errs.join(' | '));
    // 6. a desktop screen, mid-song
    const pd = await br.newPage({viewport: {width: 1280, height: 800}}); await pd.goto(url); await pd.waitForFunction(() => !document.getElementById('mic').disabled, null, {timeout: 60000});
    await pd.screenshot({path: path.join(OUT, 'live-gate-desktop.png')});
    await pd.click('#stand'); await pd.waitForFunction(() => window.__st().playing && window.__st().t > 9, null, {timeout: 40000}); await pd.screenshot({path: path.join(OUT, 'live-desktop.png')}); await pd.click('#stop');
  } finally { await br.close(); }
  // 7. a refused microphone
  const b2 = await chromium.launch({args: ['--deny-permission-prompts']});
  try {
    const p = await b2.newPage({viewport: {width: 390, height: 844}}); await p.goto(url); await p.waitForFunction(() => !document.getElementById('mic').disabled, null, {timeout: 60000});
    await p.click('#mic'); await p.waitForFunction(() => window.__st().gate && window.__st().msg, null, {timeout: 15000});
    row((await p.evaluate(() => window.__st().msg)).includes('isn’t available') || (await p.evaluate(() => window.__st().msg)).includes('No microphone'), 'a refused microphone points to the other two ways in', await p.evaluate(() => window.__st().msg));
  } finally { await b2.close(); srv.kill(); }
  console.log(fails ? `${fails} FAILED` : 'all ok');
})();
