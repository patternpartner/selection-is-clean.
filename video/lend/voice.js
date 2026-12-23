// Lend Me Your Voice: the voice engine. Everything here runs on the listener's device; nothing is sent anywhere.
// analyse(x, sr): find the word in a recording, track its pitch, place a pitch mark on every period.
// note(A, midi, sec, o): sing the word on one note for `sec` seconds (TD-PSOLA: the voice's own periods, re-spaced, so the
//   formants stay the speaker's). The consonants play at their own speed; a long note holds the LAST vowel, as a singer does.
// hold(A, midi, sec, o): the last vowel alone, sustained (the choir and the pad are made of this).
// chop(A, midi, sec, o): the word's attack only, for the stutter riff.
(function (G) {
  'use strict';
  const hz = m => 440 * Math.pow(2, (m - 69) / 12), midiOf = f => 69 + 12 * Math.log2(f / 440);
  function rng(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
  function median(a) { if (!a.length) return 0; const b = a.slice().sort((x, y) => x - y); return b[b.length >> 1]; }

  // ---- 1. find the word: frames of 10 ms, a floor from the quiet frames, the loudest run of speech (gaps under 0.25 s join)
  function trim(x, sr) {
    const F = Math.round(sr * 0.01), nF = Math.floor(x.length / F), e = new Float32Array(nF);
    for (let i = 0; i < nF; i++) { let s = 0; for (let j = i * F; j < i * F + F; j++) s += x[j] * x[j]; e[i] = Math.sqrt(s / F); }
    const sorted = Array.from(e).sort((a, b) => a - b), floor = sorted[Math.floor(nF * 0.2)] || 0, peak = sorted[nF - 1] || 0;
    if (peak < 1e-4) return null;
    const th = Math.max(floor * 3.5, peak * 0.06), runs = []; let a = -1, last = -1;
    for (let i = 0; i < nF; i++) if (e[i] > th) { if (a < 0) a = i; else if (i - last > 25) { runs.push([a, last]); a = i; } last = i; }
    if (a >= 0) runs.push([a, last]);
    let best = null, bw = -1;
    for (const [s, t] of runs) { let w = 0; for (let i = s; i <= t; i++) w += e[i] * e[i]; if (w > bw && t - s >= 8) { bw = w; best = [s, t]; } }
    if (!best) return null;
    const s0 = Math.max(0, (best[0] - 4) * F), s1 = Math.min(x.length, (best[1] + 8) * F);
    const y = x.slice(s0, Math.min(s1, s0 + Math.round(sr * 2.2)));
    let pk = 0; for (const v of y) pk = Math.max(pk, Math.abs(v));
    const g = 0.9 / pk; for (let i = 0; i < y.length; i++) y[i] *= g;
    y.asSaid = y.slice(0);                                             // the word exactly as it was said, for the song's raw moments
    level(y, sr);
    const fl = Math.min(y.length >> 1, Math.round(sr * 0.012));        // short fades: no click at either end
    for (let i = 0; i < fl; i++) { y[i] *= i / fl; y[y.length - 1 - i] *= i / fl; }
    return y;
  }

  // the word's loudness levelled across its syllables, as a vocal compressor does: a gain from a 30 ms loudness, raised toward the
  // word's loudest (square-root law, at most x4), only where there is sound. Kokoro's "SUN-shine" has its second syllable at a
  // quarter of the first, and under the band "-shine" vanished (whisper heard nonsense, twice an obscenity).
  function level(y, sr) {
    const F = Math.round(sr * 0.01), nF = Math.ceil(y.length / F), e = new Float32Array(nF);
    for (let i = 0; i < nF; i++) { let s = 0, c = 0; for (let j = Math.max(0, (i - 1) * F); j < Math.min(y.length, (i + 2) * F); j++) { s += y[j] * y[j]; c++; } e[i] = Math.sqrt(s / Math.max(1, c)); }
    let mx = 0; for (const v of e) mx = Math.max(mx, v);
    const gn = new Float32Array(nF); for (let i = 0; i < nF; i++) gn[i] = e[i] > mx * 0.04 ? Math.min(4, Math.sqrt(mx * 0.85 / Math.max(e[i], 1e-6))) : 1;
    for (let i = 0; i < nF; i++) gn[i] = Math.max(1, gn[i]);
    const sm = new Float32Array(nF); let a = 1; for (let i = 0; i < nF; i++) sm[i] = a += (gn[i] - a) * 0.35; a = sm[nF - 1]; for (let i = nF - 1; i >= 0; i--) sm[i] = a += (sm[i] - a) * 0.35;
    let pk = 0; for (let i = 0; i < y.length; i++) { const k = i / F - 0.5, j = Math.max(0, Math.min(nF - 1, Math.floor(k))), f = Math.max(0, Math.min(1, k - j)); y[i] *= sm[j] * (1 - f) + sm[Math.min(nF - 1, j + 1)] * f; pk = Math.max(pk, Math.abs(y[i])); }
    for (let i = 0; i < y.length; i++) y[i] *= 0.9 / pk;
  }

  // ---- 2. pitch: YIN on a 5 ms hop, 70-500 Hz; voiced where the dip is clear and the frame is loud enough
  function yin(x, sr) {
    const hop = Math.round(sr * 0.005), W = Math.round(sr * 0.03), tmin = Math.floor(sr / 500), tmax = Math.ceil(sr / 70);
    const n = Math.max(0, Math.floor((x.length - W - tmax) / hop)), f0 = new Float32Array(n), ap = new Float32Array(n), rms = new Float32Array(n);
    const d = new Float32Array(tmax + 1);
    for (let i = 0; i < n; i++) {
      const o = i * hop; let r = 0;
      for (let j = 0; j < W; j++) r += x[o + j] * x[o + j]; rms[i] = Math.sqrt(r / W);
      for (let t = tmin - 1; t <= tmax; t++) { let s = 0; for (let j = 0; j < W; j++) { const v = x[o + j] - x[o + j + t]; s += v * v; } d[t] = s; }
      let run = 0, best = -1, bv = 1;
      for (let t = 1; t <= tmax; t++) {
        if (t < tmin - 1) { run += d[t] = (() => { let s = 0; for (let j = 0; j < W; j++) { const v = x[o + j] - x[o + j + t]; s += v * v; } return s; })(); continue; }
        run += d[t]; const c = d[t] * t / (run || 1);
        if (t >= tmin && c < 0.18) {                                     // first dip under the threshold: walk to its bottom
          let tt = t, cv = c, rr = run;
          while (tt + 1 <= tmax) { rr += d[tt + 1]; const c2 = d[tt + 1] * (tt + 1) / rr; if (c2 > cv) break; cv = c2; tt++; }
          best = tt; bv = cv; break;
        }
        if (t >= tmin && c < bv) bv = c;
      }
      if (best > 0) {                                                    // parabolic refinement
        const a = d[best - 1], b = d[best], c = d[Math.min(tmax, best + 1)], den = a - 2 * b + c;
        const off = den ? 0.5 * (a - c) / den : 0; f0[i] = sr / (best + Math.max(-1, Math.min(1, off)));
      }
      ap[i] = bv;
    }
    return {hop, W, f0, ap, rms};
  }

  function analyse(raw, sr) {
    const x = trim(raw, sr); if (!x) return null;
    const P = yin(x, sr), n = P.f0.length;
    let pk = 0; for (const v of P.rms) pk = Math.max(pk, v);
    const voiced = new Uint8Array(n);
    for (let i = 0; i < n; i++) voiced[i] = P.f0[i] > 0 && P.ap[i] < 0.25 && P.rms[i] > pk * 0.05 ? 1 : 0;
    const vf = []; for (let i = 0; i < n; i++) if (voiced[i]) vf.push(P.f0[i]);
    if (vf.length < 6) return null;
    const med = median(vf);
    const f = new Float32Array(n);                                       // octave errors folded toward the median, then smoothed
    for (let i = 0; i < n; i++) if (voiced[i]) { let v = P.f0[i]; while (v > med * 1.6) v /= 2; while (v < med / 1.6) v *= 2; f[i] = v; }
    for (let i = 0; i < n; i++) if (voiced[i]) { const w = []; for (let k = -2; k <= 2; k++) if (voiced[i + k]) w.push(f[i + k]); f[i] = median(w); }
    for (let i = 1; i < n - 1; i++) if (!voiced[i] && voiced[i - 1] && voiced[i + 1]) { voiced[i] = 1; f[i] = (f[i - 1] + f[i + 1]) / 2; }
    const frameAt = s => Math.max(0, Math.min(n - 1, Math.round((s - P.W / 2) / P.hop)));
    // pitch marks: on voiced stretches, one per period at the strongest peak of a smoothed copy; elsewhere every 5 ms
    const lp = new Float32Array(x.length); { let a = 0; const k = Math.exp(-2 * Math.PI * 900 / sr); for (let i = 0; i < x.length; i++) lp[i] = a = (1 - k) * x[i] + k * a; }
    const marks = [], per = [], vm = [];
    let s = 0;
    while (s < x.length) {
      const fi = frameAt(s);
      if (voiced[fi] && f[fi] > 0) {
        const T = sr / f[fi], lo = Math.max(0, Math.round(s - (marks.length && vm[vm.length - 1] ? 0.25 * T : 0))), hi = Math.min(x.length - 1, Math.round(s + (marks.length && vm[vm.length - 1] ? 0.25 * T : T)));
        let m = lo, mv = -1; for (let j = lo; j <= hi; j++) if (lp[j] > mv) { mv = lp[j]; m = j; }
        if (marks.length && m <= marks[marks.length - 1]) m = marks[marks.length - 1] + 1;
        marks.push(m); per.push(T); vm.push(1); s = m + T;
      } else { const T = Math.round(sr * 0.005); marks.push(Math.round(s)); per.push(T); vm.push(0); s += T; }
    }
    // the stretches of voice; the LAST one long enough holds a long note (a singer holds the last vowel)
    const runs = []; let a = -1;
    for (let i = 0; i <= n; i++) { if (i < n && voiced[i]) { if (a < 0) a = i; } else if (a >= 0) { runs.push([a, i - 1]); a = -1; } }
    const toS = i => Math.round(i * P.hop + P.W / 2);
    const vs = toS(runs[0][0]), ve = toS(runs[runs.length - 1][1]);
    // which vowel a long note holds: the last syllable's, as a singer would, unless it is too short or too quiet to hold (kokoro's
    // "SUN-shine" has 65 ms of quiet "-ine"; holding it gave "Suncheon"), then the loudest one
    const sm = i => { let s = 0, c = 0; for (let k = -3; k <= 3; k++) if (i + k >= 0 && i + k < n && voiced[i + k]) { s += P.rms[i + k] * (1 - P.ap[i + k]); c++; } return c ? s / c : 0; };
    const peakOf = r => { let m = 0; for (let i = r[0]; i <= r[1]; i++) m = Math.max(m, sm(i)); return m; };
    const okRuns = runs.filter(r => r[1] - r[0] >= 10); if (!okRuns.length) okRuns.push(runs.reduce((b, r) => (r[1] - r[0] > b[1] - b[0] ? r : b), runs[0]));
    const loud = okRuns.reduce((b, r) => (peakOf(r) > peakOf(b) ? r : b), okRuns[0]); let hr = okRuns[okRuns.length - 1];
    if ((hr[1] - hr[0]) * P.hop < (V.cfg.minLast || 0.08) * sr || peakOf(hr) < 0.3 * peakOf(loud)) hr = loud;
    const h0 = toS(hr[0]), h1 = toS(hr[1]);
    // within it: the steadiest, loudest frame between 45% and 80% of it (55-85% of a run long enough to be several syllables)
    let hold = Math.round(h0 + 0.5 * (h1 - h0)), hb = -1;
    const long = (hr[1] - hr[0]) * P.hop > 0.2 * sr, ha = long ? 0.55 : 0.45, hb2 = long ? 0.85 : 0.8;
    for (let i = Math.round(hr[0] + ha * (hr[1] - hr[0])); i <= hr[0] + hb2 * (hr[1] - hr[0]); i++) { const sc = P.rms[i] * (1 - P.ap[i]); if (sc > hb) { hb = sc; hold = toS(i); } }
    // syllables: dips of 6 dB in the loudness of the voiced span
    let syl = 1; { let up = false, mx = 0; for (let i = runs[0][0]; i <= runs[runs.length - 1][1]; i++) { const r = P.rms[i]; if (r > mx) mx = r; if (!up && r > pk * 0.35) { up = true; } else if (up && r < mx * 0.5) { up = false; mx = r; syl++; } } syl = Math.max(1, Math.min(4, syl - 0)); }
    const fAt = smp => { const i = frameAt(smp); return voiced[i] ? f[i] : 0; };
    const fh = fAt(hold) || med;
    return {fh, x, said: x.asSaid, sr, marks: Int32Array.from(marks), per: Float32Array.from(per), vm: Uint8Array.from(vm), med, m0: midiOf(med), vs, ve, h0, h1, hold, len: x.length, fAt, syl, dur: x.length / sr};
  }

  function nearest(A, t) { let lo = 0, hi = A.marks.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (A.marks[m] < t) lo = m; else hi = m; } return t - A.marks[lo] < A.marks[hi] - t ? lo : hi; }

  // ---- 3. TD-PSOLA. tmap(i) -> sample of the source to read at output sample i; f(i) -> Hz wanted (0: keep the source's own)
  function psola(A, outLen, tmap, fwant, opt) {
    const y = new Float32Array(outLen), sr = A.sr, voicedOnly = opt && opt.voicedOnly;
    let t = 0;
    while (t < outLen) {
      let k = nearest(A, tmap(t));
      if (voicedOnly && !A.vm[k]) { let a = k, b = k; while (a > 0 && !A.vm[a]) a--; while (b < A.marks.length - 1 && !A.vm[b]) b++; k = A.vm[a] ? a : b; }
      const Ta = A.per[k], c = A.marks[k], v = A.vm[k], fw = v ? fwant(t) : 0;
      const Ts = fw > 0 ? sr / fw : Ta, L = Math.round(Ta), g = v ? Math.min(1.6, Ts / Ta) : 1;
      for (let j = -L; j <= L; j++) {
        const si = c + j, oi = Math.round(t) + j; if (si < 0 || si >= A.len || oi < 0 || oi >= outLen) continue;
        y[oi] += A.x[si] * g * 0.5 * (1 + Math.cos(Math.PI * j / L));
      }
      t += v ? Ts : Ta;
    }
    return y;
  }

  // the pitch line of a sung note: a small scoop into it, vibrato that grows after a quarter second, a trace of the speaker's own
  // movement kept (keep: 0 flat as a machine, 1 as spoken), and the transposition
  function line(A, midi, o, tmap) {
    const sr = A.sr, f = hz(midi), keep = o.keep == null ? 0.08 : o.keep, vib = o.vib == null ? 1 : o.vib, ph = (o.seed || 0) * 1.7;
    return i => {
      const t = i / sr; let c = 0;
      if (o.scoop !== false) c -= 0.7 * Math.exp(-t / 0.05);
      if (vib) c += vib * 0.28 * Math.min(1, Math.max(0, (t - 0.25) / 0.5)) * Math.sin(2 * Math.PI * 5.3 * t + ph);
      if (o.bend) c += o.bend * Math.min(1, t / (o.bendT || 0.3));
      if (keep) { const fs = A.fAt(tmap(i)); if (fs > 0) c += keep * 12 * Math.log2(fs / A.fh); }   // relative to the held vowel: the hold sits on the note
      return f * Math.pow(2, (c + (o.cents || 0) / 100) / 12);
    };
  }

  // the time map of a note `sec` long: the word up to the hold point at its own speed, the hold point stretched, the rest at its
  // own speed. A note shorter than the word squeezes the vowel (never the consonants) down to 60%, then is cut with a fade.
  function note(A, midi, sec, o) {
    o = o || {}; const sr = A.sr, r = rng((o.seed || 1) * 977 + midi);
    // a sung note keeps the word whole: the vowel is held at most maxHold seconds longer than spoken, and the note ends with the word
    // (a vowel stretched over a second and a half turned "maybe" into "many" and "yes" into "yeah"); the choir does the long sustains
    const cap = Math.round(sr * (o.maxHold == null ? 0.3 : o.maxHold)), out = Math.min(Math.round(sec * sr), A.len + cap);
    const head = A.hold, tail = A.len - A.hold, extra = out - A.len;
    let tmap;
    if (extra >= 0) {
      const span = Math.max(1, Math.min(A.hold - A.h0, A.h1 - A.hold, Math.round(sr * 0.015))), p1 = r() * 6.28, p2 = r() * 6.28;
      const drift = i => span * (0.6 * Math.sin(2 * Math.PI * 0.7 * i / sr + p1) + 0.4 * Math.sin(2 * Math.PI * 1.9 * i / sr + p2));   // a held vowel, not a buzz
      tmap = i => i < head ? i : i < head + extra ? A.hold + drift(i - head) * Math.min(1, (i - head) / (0.05 * sr)) : i - extra;
    } else {
      const sq = Math.max(0.6, (A.len + extra) / A.len), a = A.vs, b = A.ve;
      tmap = i => { const vlen = (b - a) * sq; return i < a ? i : i < a + vlen ? a + (i - a) / sq : b + (i - a - vlen); };
    }
    const y = psola(A, out, tmap, line(A, midi, o, tmap));
    const fo = Math.min(out, Math.round(sr * (o.fade || 0.06))); for (let i = 0; i < fo; i++) y[out - 1 - i] *= i / fo;
    return y;
  }

  // the last vowel alone, held: the choir's and the pad's material
  function hold(A, midi, sec, o) {
    o = o || {}; const sr = A.sr, out = Math.round(sec * sr), r = rng((o.seed || 1) * 131 + midi * 7);
    const span = Math.max(1, Math.min(A.hold - A.h0, A.h1 - A.hold, Math.round(sr * 0.015))), p1 = r() * 6.28, p2 = r() * 6.28;
    const tmap = i => A.hold + span * (0.6 * Math.sin(2 * Math.PI * 0.6 * i / sr + p1) + 0.4 * Math.sin(2 * Math.PI * 1.7 * i / sr + p2));
    const y = psola(A, out, tmap, line(A, midi, Object.assign({scoop: false, keep: 0}, o), tmap), {voicedOnly: true});
    const fi = Math.round(sr * (o.attack == null ? 0.25 : o.attack)), fo = Math.round(sr * (o.release == null ? 0.4 : o.release));
    for (let i = 0; i < out; i++) { let g = 1; if (i < fi) g = i / fi; if (out - i < fo) g = Math.min(g, (out - i) / fo); y[i] *= g; }
    return y;
  }

  // the attack of the word (up to a little past the first vowel's start), on a pitch, for the stutter riff
  function chop(A, midi, sec, o) {
    o = o || {}; const sr = A.sr, out = Math.round(sec * sr), lim = Math.min(A.len, A.vs + Math.round(sr * 0.09));
    const tmap = i => Math.min(i, lim);
    const y = psola(A, out, tmap, line(A, midi, Object.assign({scoop: false, vib: 0, keep: 0}, o), tmap));
    const fo = Math.round(out * 0.5); for (let i = 0; i < fo; i++) y[out - 1 - i] *= Math.pow(i / fo, 1.5);
    return y;
  }

  // which octave of a melody sits nearest the speaker: the median of the melody moved by whole octaves toward theirs
  // (people sing a little above the pitch they speak at, so the aim is four semitones over it, and going down costs more than up)
  function octave(A, mel) { const mm = median(mel); let best = 0, bd = 1e9; for (let o = -36; o <= 24; o += 12) { const d = mm + o - (A.m0 + 4), c = d < 0 ? -1.5 * d : d; if (c < bd) { bd = c; best = o; } } return best; }

  const V = {analyse, note, hold, chop, octave, hz, midiOf, psola, cfg: {}};
  if (typeof module !== 'undefined' && module.exports) module.exports = V; else G.LendVoice = V;
})(typeof self !== 'undefined' ? self : this);
