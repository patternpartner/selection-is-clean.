// #551: per leg of a long field alone: new functions, ticks, per tick, mean size of new, inputs held, universes at 12 and when the
// first reached 12, renderer peak.   node lab/port/analyse-night.js ln1
const fs=require('fs'),N=process.argv[2]||'ln1',D=__dirname+'/out-long/';
const R=fs.readFileSync(D+N+'.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(r=>r.F!==undefined);
const L={};let first12=null;for(const r of R){const g=L[r.leg]||(L[r.leg]={n:0,sz:0,last:null});g.last=r;if(r.D&&r.D.n){g.n+=r.D.n;g.sz+=r.D.n*r.D.mean;}
 if(first12===null&&r.OPEN&&r.OPEN.n&&r.OPEN.n['12'])first12=r.t;}
let pF=0,pK=0;for(const l of Object.keys(L).sort((a,b)=>a-b)){const z=L[l].last,mf=D+N+'-leg'+l+'.mem';
 const mem=fs.existsSync(mf)?Math.max(0,...fs.readFileSync(mf,'utf8').split('\n').map(x=>+(x.match(/total=(\d+)/)||[0,0])[1])):'';
 const nF=z.F-pF,nK=z.K-pK;console.log('leg',l,'t',z.t,'F',z.F,'new',nF,'ticks',nK,'perTick',(nF/Math.max(1,nK)).toFixed(1),'meanSz',(L[l].sz/Math.max(1,L[l].n)).toFixed(1),
  'U',z.U,'A',z.A,'open',JSON.stringify(z.OPEN&&z.OPEN.n),'at12',(z.OPEN&&z.OPEN.n&&z.OPEN.n['12'])||0,'memPeakMB',mem);pF=z.F;pK=z.K;}
console.log('first universe at 12 inputs: t =',first12);
// #552: per leg, each universe's finds (slot [3], since its boot) per tick and per second within the leg, grouped by inputs held
// at the leg's end (slot [10]): do universes at the 12-input ceiling keep finding?
if (process.env.BYIN) { const legs = {}; for (const r of R) (legs[r.leg] = legs[r.leg] || []).push(r);
  for (const l of Object.keys(legs).sort((a, b) => a - b)) { const a = legs[l][0], z = legs[l][legs[l].length - 1], dt = z.t - a.t; if (dt <= 0) continue;
    const A = {}; for (const s of a.slots) A[s[0]] = s; const g = {};
    for (const s of z.slots) { const p = A[s[0]]; if (!p || s[4] !== p[4]) continue; const k = s[10], e = g[k] || (g[k] = { u: 0, n: 0, k: 0 }); e.u++; e.n += s[3] - p[3]; e.k += s[1] - p[1]; }
    console.log('leg', l, Object.keys(g).sort((x, y) => x - y).map(k => k + 'in:' + g[k].u + 'u ' + (g[k].n / Math.max(1, g[k].k)).toFixed(0) + '/tick ' + (g[k].n / g[k].u / dt).toFixed(0) + '/s/u').join(' | ')); } }
// #553: per leg, the share of outputs refused because the payment table was full (slot [12] = ev, counters since boot; differenced
// within each leg per universe, skipping a universe that re-booted), beside new per tick.   EV=1 node lab/port/analyse-night.js ln3
if (process.env.EV) { const legs = {}; for (const r of R) (legs[r.leg] = legs[r.leg] || []).push(r);
  for (const l of Object.keys(legs).sort((a, b) => a - b)) { const a = legs[l][0], z = legs[l][legs[l].length - 1]; const A = {}; for (const s of a.slots) A[s[0]] = s;
    let o = 0, f = 0, p = 0; for (const s of z.slots) { const q = A[s[0]]; if (!q || !s[12] || !q[12] || s[4] !== q[4]) continue; o += s[12].outs - q[12].outs; f += s[12].full - q[12].full; p += s[12].paid - q[12].paid; }
    console.log('leg', l, 'outs', o, 'full', f, 'fullShare', (f / Math.max(1, o)).toFixed(4), 'paidShare', (p / Math.max(1, o)).toFixed(4)); } }
// #554: LIFE=1: for each universe that falls under 1,000 alive, per minute from 10 minutes before the fall to 3 legs after, the
// per-minute differences of the life counters (slot [13]: b, dP, dA, dE, pN, pD cumulative since boot; sM, al), beside the healthy
// universes' per-creature rates in the same minutes. A universe that re-booted between two samples is skipped for that minute.
if (process.env.LIFE) { const K = ['b', 'dP', 'dA', 'dE', 'pN', 'pD'];
  const fell = {}; for (const r of R) for (const s of r.slots) if (s[13] && s[2] < 1000 && fell[s[0]] === undefined) fell[s[0]] = r.t;
  const legT = {}; for (const r of R) legT[r.leg] = r.t;
  for (const u of Object.keys(fell)) { const t0 = fell[u], fl = R.find(r => r.t === t0).leg, tEnd = legT[fl + 3] || Infinity; console.log('== ' + u + ' falls at t ' + t0 + ' (leg ' + fl + ')');
    let p = null, ph = null;
    for (const r of R) { if (r.t < t0 - 600 || r.t > tEnd) { p = null; ph = null; continue; } const s = r.slots.find(x => x[0] === u); if (!s || !s[13]) { p = null; continue; }
      let H = { n: 0, b: 0, dP: 0, dA: 0, dE: 0, pN: 0, pD: 0, sM: 0, k: 0 }; const hs = r.slots.filter(x => x[13] && x[2] >= 1000 && !(x[0] in fell));
      if (ph) for (const h of hs) { const q = ph[h[0]]; if (!q || q[4] !== h[4]) continue; for (const k of K) H[k] += h[13][k] - q[13][k]; H.n += h[2]; H.sM += h[13].sM; H.k++; }
      if (p && p[4] === s[4]) { const d = {}; for (const k of K) d[k] = s[13][k] - p[13][k];
        console.log(' t ' + r.t + ' al ' + s[2] + ' ' + K.map(k => k + ' ' + d[k]).join(' ') + ' sM ' + (+s[13].sM).toFixed(3)
          + (H.k ? ' | healthy per creature: b ' + (H.b / H.n).toFixed(3) + ' pN ' + (H.pN / H.n).toFixed(3) + ' dP ' + (H.dP / H.n).toFixed(3) + ' sM ' + (H.sM / H.k).toFixed(3) : '')); }
      p = s; ph = {}; for (const h of r.slots) ph[h[0]] = h; } } }
