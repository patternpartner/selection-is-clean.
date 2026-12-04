#!/usr/bin/env python3
"""Builds the live universe page's files into video/live-universe/dist/ (not committed: it carries a copy of engine.html):
  index.html     the page (from page.html)
  sim.worker.js  the repo's sim.worker.js with one addition: a 'voices' request, answered inside the engine's scope, that reports
                 each living lineage's size and mean tend[0], the new lineages with their parents (createLineage wrapped, no draws),
                 the functions computed for the first time since the last call (the lifetime record, read by index) and the inputs held
  engine.txt     engine.html, unchanged, served as text for the worker to fetch
Run: python3 video/live-universe/build.py"""
import os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
D = os.path.join(HERE, 'dist'); os.makedirs(D, exist_ok=True)
w = open(os.path.join(ROOT, 'sim.worker.js')).read()
VOICES = r"""
const VOICES =
  '\n;try{var __vLin=[];var __vC=createLineage;createLineage=function(p,s){var l=__vC.apply(this,arguments);__vLin.push([l,p|0]);return l;};' +
  'var __vO=(typeof oLogN!=="undefined")?oLogN:0;' +
  '__inst.api.voices=function(){try{var agg={},n=0;for(var i=0;i<N;i++){if(!palive[i])continue;n++;var l=pLin[i],a=agg[l];if(!a)a=agg[l]=[0,0];a[0]++;a[1]+=tend[i*DIMS];}' +
  'var lin=[];for(var k in agg)lin.push([+k,agg[k][0],agg[k][1]/agg[k][0]]);' +
  'var fn=[],tot=0;if(typeof oLogN!=="undefined"&&oLogK){tot=oLogN-__vO;var st=Math.max(__vO,oLogN-300);for(var q=st;q<oLogN;q++)fn.push([oLogK[q],oLogZ[q],oLogM[q]]);__vO=oLogN;}' +
  'var nl=__vLin;__vLin=[];return {tick:tick,alive:n,lin:lin,fn:fn,fnNew:tot,ever:(typeof oLogN!=="undefined")?oLogN:0,inputs:(typeof tNin!=="undefined")?tNin:5,nl:nl};' +
  '}catch(e){return {err:String(e&&e.message)};}};}catch(_v){}';
"""
anchor = "\n// ═══ #414"
assert w.count("const fn = new Function(...ENGINE_PARAMS, 'globalThis', src + BRIDGE);") == 1
w = w.replace("const fn = new Function(...ENGINE_PARAMS, 'globalThis', src + BRIDGE);",
              "const fn = new Function(...ENGINE_PARAMS, 'globalThis', src + BRIDGE + VOICES);")
i = w.index("const BRIDGE =")
w = w[:i] + VOICES.strip() + "\n\n" + w[i:]
h = "  if (d.type === 'seen') {"
assert w.count(h) == 1
w = w.replace(h, "  if (d.type === 'voices') { let r = null; try { r = api() && api().voices ? api().voices() : null; } catch (e) { r = { err: String(e && e.message) }; }\n"
                 "    this.post({ type: 'voices', v: r }); return; }\n" + h)
open(os.path.join(D, 'sim.worker.js'), 'w').write(w)
shutil.copy(os.path.join(ROOT, 'engine.html'), os.path.join(D, 'engine.txt'))
shutil.copy(os.path.join(HERE, 'page.html'), os.path.join(D, 'index.html'))
print('built', D, os.path.getsize(os.path.join(D, 'engine.txt')))
