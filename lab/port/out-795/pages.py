import sys,os
R=sys.argv[1]
def ed(f,L):
    p=os.path.join(R,f); s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('sim.worker.js',[
("'__inst.api.score=function(){try{","// #795: bar, bars - how many bars of the kinds' song are wanted, from which (none: from where this universe's age puts it); k is null where no kind has one\n  '__inst.api.score=function(bar,bars){try{"),
("return {tick:tick,epoch:e,alive:alive,paid:paid,v:v,h:h};}catch(err)","var k=null,b0=bar>=0?bar:(((genome.totalTicks|0)/50)|0)%2048;try{if(typeof askSong===\"function\"&&bars>0)k=askSong(b0,Math.min(8,bars));}catch(e2){}return {tick:tick,epoch:e,alive:alive,paid:paid,v:v,h:h,b:b0,k:k};}catch(err)"),
("api().score ? api().score() : null","api().score ? api().score(d.bar, d.bars) : null"),
])
ed('universe.html',[
("  // - A dead world, or one where nobody was paid, is silent. A world without TASKS is silent.\n","""  // - A dead world, or one where nobody was paid, is silent. A world without TASKS is silent.
  // #795 - WHERE THERE ARE ORGANISMS THE KINDS SING INSTEAD, and do not stop between epochs. The four largest kinds are four
  //   voices; each plays the three skills woven into its disc (engine.html askSong), a table read step by step, its weightiest
  //   inputs quickest. The largest kind is lowest and slowest; a kind's colour sets its place in the scale, its disc's side of
  //   the picture its side here, its share of the living its loudness. Bars are asked for four at a time, as each request makes
  //   the worker finish its tick. A world that does not tick between two requests rests.
"""),
("    function label(t){ if (btn) btn.textContent = narrow(t); }\n    function note(","""    function label(t){ if (btn) btn.textContent = narrow(t); }
    var SONG = 4, SBAR = 3.84, ROOT = [146.83, 293.66, 587.33, 440], PART = [[1,0.55,0.3,0.12,0.06],[1,0.3,0.14,0.05],[1,0.12,0.2],[1,0.5,0.06]], LONG = [6,5,4,8], RISE = [0.02,0.008,0.004,0.16], LOUD = [0.7,0.5,0.34,0.26];
    var rings = [], beats = [], song = -1, end = 0, asking = false, songTick = -1, waves = null, hall = null;
    function ring(t, f, g, dur, rise, wave, pan){
      var o = ac.createOscillator(), a = ac.createGain(), p = ac.createStereoPanner ? ac.createStereoPanner() : null;
      o.setPeriodicWave(wave); o.frequency.value = f;
      a.gain.setValueAtTime(0.0001, t); a.gain.exponentialRampToValueAtTime(Math.max(0.0002, g), t + rise); a.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(a); if (p){ p.pan.value = pan; a.connect(p); a = p; } a.connect(out); a.connect(hall);
      o.start(t); o.stop(t + dur + 0.03);
    }
    function room(){ // the voices' instruments, and a small hall made of falling noise (the same each time)
      waves = PART.map(function(h){ var n = h.length + 1, re = new Float32Array(n), im = new Float32Array(n); h.forEach(function(x, q){ im[q + 1] = x; }); return ac.createPeriodicWave(re, im); });
      var n = Math.floor(ac.sampleRate * 1.8), b = ac.createBuffer(2, n, ac.sampleRate), s = 7; for (var c = 0; c < 2; c++){ var d = b.getChannelData(c), y = 0; for (var q = 0; q < n; q++){ s = (Math.imul(s, 1103515245) + 12345) >>> 0; y += ((s / 2147483648 - 1) - y) * 0.35; d[q] = y * Math.pow(1 - q / n, 3); } }
      var v = ac.createConvolver(), w = ac.createGain(); v.buffer = b; w.gain.value = 0.35; v.connect(w); w.connect(out); hall = v;
    }
    // the disc that sounds is ringed with light for as long as its note lasts
    function show(){
      for (var q = 0; q < 4; q++){ var d = document.createElement('div'); d.style.cssText = 'position:fixed;z-index:4;pointer-events:none;border-radius:50%;opacity:0;box-sizing:border-box;border:3px solid'; document.body.appendChild(d); rings.push({ d:d, t:-9, l:0, v:null }); }
      (function frame(){ var now = on && ac ? ac.currentTime : 1e9; while (beats.length && beats[0][0] <= now){ var b = beats.shift(), R = rings[b[1]]; R.t = b[0]; R.l = b[3]; if (R.v !== b[2]){ R.v = b[2]; var w = innerWidth, k = b[2].rad * w, y = R.d.style; y.left = (b[2].x * w - k - 3) + 'px'; y.top = (b[2].y * innerHeight - k - 3) + 'px'; y.width = y.height = (2 * k + 6) + 'px'; y.color = b[2].col; y.borderColor = b[2].col; y.boxShadow = '0 0 14px 2px ' + b[2].col; } }
        rings.forEach(function(R){ var a = now - R.t, e = a < R.l ? 1 : Math.exp((R.l - a) * 5); R.d.style.opacity = e < 0.02 ? 0 : (0.9 * e).toFixed(2); });
        if (on) requestAnimationFrame(frame); else { rings.forEach(function(R){ R.d.remove(); }); rings = []; beats = []; } })();
    }
    function sing(s){
      if (!waves) room(); var t0 = Math.max(ac.currentTime + 0.08, end), step = SBAR / 32, n = 0;
      s.k.forEach(function(v, r){ var at = Math.min(4, Math.floor(v.hue / 72)), pan = Math.max(-0.8, Math.min(0.8, v.x * 2 - 1)), g = LOUD[r] * Math.sqrt(Math.min(1, v.share * 2));
        v.notes.forEach(function(x){ var d = at + x[1]; n++; beats.push([t0 + x[0] * step, r, v, x[2] * v.div * step]); ring(t0 + x[0] * step, ROOT[r] * Math.pow(2, (Math.floor(d / 5) * 12 + PENT[d % 5]) / 12), g * (x[0] % 8 ? 0.8 : 1), step * (LONG[r] + (x[2] - 1) * v.div), RISE[r], waves[r], pan); }); });
      beats.sort(function(a, b){ return a[0] - b[0]; }); if (!rings.length) show();
      end = t0 + SONG * SBAR; song = s.b + SONG;
      lastPlayed = { epoch: s.epoch, voices: s.k.length, kinds: s.k.length, held: 0, notes: n, bar: SBAR, at: s.b, paid: s.paid, alive: s.alive };
      label('🔊 ' + s.k.length + (s.k.length === 1 ? ' kind' : ' kinds'));
    }
    function note("""),
("      if (!on) return;\n      ask('score', null).then(function(s){\n        if (!on) return;\n","""      if (!on || asking || end - ac.currentTime > 5) return;
      asking = true;
      ask('score', { bar: song, bars: SONG }).then(function(s){
        asking = false;
        if (!on) return;
        if (s && s.k && s.alive){ if (s.tick === songTick){ label('🔊 resting'); return; } songTick = s.tick; sing(s); return; }
"""),
("on = true; next = 0; lastEpoch = -1;","on = true; next = 0; lastEpoch = -1; song = -1; end = 0; asking = false; songTick = -1;"),
])
