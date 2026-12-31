# #771: A SECOND, OLDER COPY OF EVERY POPULATION, in a database of its own.   python3 spare.py universe.html OUT sim.worker.js OUT index.html OUT
import sys
def ed(p,q,L):
    s=open(p).read()
    for a,b,n in L: assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
    open(q,'w').write(s)
ed(sys.argv[1],sys.argv[2],[
 ("  function popGet(){\n    return popDB().then(function(db){ popOpened = true;","""  // #771: THE SPARE. Twice a universe came back from founders after hours because its record was gone at the close (#821, #847), and the
  // cause is not known. So the worker puts every fifth snapshot it stores into a second database as well (selection_spare, the same key),
  // and a universe whose own record is missing or cannot be read starts from that one: some minutes older, not hours. An extinction or a
  // loaded file deletes both.
  var popSpareUsed = false;
  function spareDB(){ return new Promise(function(res, rej){ try { var r = indexedDB.open('selection_spare', 1);
    r.onupgradeneeded = function(){ try { r.result.createObjectStore('pop'); } catch(e){} };
    r.onsuccess = function(){ var db = r.result; db.onversionchange = function(){ try { db.close(); } catch(e){} }; res(db); };
    r.onerror = function(){ rej(r.error); }; r.onblocked = function(){ rej(new Error('blocked')); }; } catch(e){ rej(e); } }); }
  function popGet(){ return popRead(popDB).then(function(v){ if (v) return v; return popRead(spareDB).then(function(w){ popSpareUsed = !!w; return w; }); }); }
  function popRead(from){
    return from().then(function(db){ popOpened = true;""",1),
 (".objectStore('pop').delete(PKEY); } catch(e){} }).catch(function(){}); } catch(e){} }",".objectStore('pop').delete(PKEY); } catch(e){} }).catch(function(){}); } catch(e){}\n    try { spareDB().then(function(db){ try { var tx = db.transaction('pop', 'readwrite'); tx.objectStore('pop').delete(PKEY); tx.oncomplete = function(){ db.close(); }; } catch(e){} }).catch(function(){}); } catch(e){} }   // #771: and its spare",1),
 ("if (r) r.popMs = popMs;","if (r) r.popMs = popMs; if (r && popSpareUsed) r.spare = 1;",1),
])
ed(sys.argv[3],sys.argv[4],[
 ("      if (!this.halted) this.post({ type: 'pop', landed: job.seq });\n","""      if (!this.halted) this.post({ type: 'pop', landed: job.seq });
      /* #771: every fifth stored snapshot, the third first, goes into a second database too (see universe.html); a failure here costs nothing but the spare */
      if (this.popLanded % 5 === 3 && !this.halted) try { const sd = await spareDb(); await new Promise((res, rej) => { try { const tx = sd.transaction('pop', 'readwrite'); tx.objectStore('pop').put(job.rec ? { g: job.g, b: blob, rk: job.rec.k, rz: job.rec.z, rm: job.rec.m } : (job.g ? { g: job.g, b: blob } : blob), this.pkey); tx.oncomplete = res; tx.onerror = () => rej(tx.error); tx.onabort = () => rej(tx.error); if (tx.commit) tx.commit(); } catch (e) { rej(e); } }); this.popSpared = (this.popSpared | 0) + 1; } catch (_) {}
""",1),
 ("// #418: post the genome the engine wrote in this turn","""let __spDbP = null;   // #771
function spareDb() {
  if (__spDbP) return __spDbP;
  __spDbP = new Promise((res, rej) => { try { const r = indexedDB.open('selection_spare', 1);
    r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (_) {} };
    r.onsuccess = () => { const db = r.result; db.onversionchange = () => { try { db.close(); } catch (_) {} __spDbP = null; }; res(db); };
    r.onerror = () => { __spDbP = null; rej(r.error); }; r.onblocked = () => { __spDbP = null; rej(new Error('blocked')); };
  } catch (e) { __spDbP = null; rej(e); } });
  return __spDbP;
}
// #418: post the genome the engine wrote in this turn""",1),
 ("fail:__inst.popFail|0,","fail:__inst.popFail|0,spared:__inst.popSpared|0,",1),
])
ed(sys.argv[5],sys.argv[6],[("try{ indexedDB.deleteDatabase('selection_pop'); }","try{ indexedDB.deleteDatabase('selection_pop'); indexedDB.deleteDatabase('selection_spare'); }",2)])
