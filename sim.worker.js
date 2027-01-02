// sim.worker.js — runs the EXISTING simulation (engine.html's script) on a background thread.
//
// Why this exists: the simulation is single-threaded and, as the creature grows richer
// (deep atoms, DIMS=32, a coherent cosmos of 6 daughter-worlds), a single tick got heavy
// enough to block the main thread on a phone -> "Chrome isn't responding". A Web Worker
// runs the sim off the main thread: it can take as long as it likes per tick and the PAGE
// never freezes. The simulation math is byte-for-byte the current code — we do not fork it,
// we fetch engine.html, pull out its <script>, and run it here under a small DOM/canvas shim
// (the same idea harness.js uses to run it headless).
//
// Provenance: the move to a worker was predicted several iterations ago as the eventual
// architecture once the organism outgrew single-threaded phone execution. This is that step.
//
// ═══ #162 — ONE WORKER, SEVERAL UNIVERSES ═══════════════════════════════════════════════════
// This file used to be one worker, one universe, and everything in it was a module-level
// singleton: one `offscreen`, one `lsStore`, one `self.document`, one `self.__api`. Nine
// universes therefore meant nine workers, and nine workers means nine V8 ISOLATES.
//
// That turned out to be the whole of the field's memory problem. Measured (OEE-NOTES, "where the
// field's memory actually goes"): nine copies of the 1.77 MB engine source cost 316 MB; compiling
// them added 31 MB; booting them added 12 MB; RUNNING them added 1,077 MB. The memory was never
// the code and never the data — it is per-isolate heap slack, headroom V8 grants each isolate
// because each allocates hard every tick. Nine universes packed into three workers ran the same
// simulation for 815 MB instead of 1,309, with slightly MORE throughput and more particles alive.
// A control (three shells, nine isolates: 1,381 MB) confirms it is the isolates, not the frames.
//
// So a worker now hosts one universe PER CONNECTION. Every shell (universe.html) opens its own
// port; several shells may land on the same worker. The message protocol is unchanged — a port
// behaves exactly like the old dedicated worker did — and the dedicated-worker path is still here
// verbatim for browsers without SharedWorker.
//
// What made this cheap is that engine.html was ALREADY re-entrant, by construction rather than by
// design: the boot is `new Function(src)()`, and a second call builds a second scope with its own
// `genome`, its own typed arrays and its own loop. The only thing standing between one call and
// two was that the shim lived on the global. So the shim moved off the global: each universe's
// document/localStorage/location/window are passed to the engine AS FUNCTION PARAMETERS, which
// shadow the globals inside the engine's own scope. No `with`, no source rewriting, no
// per-instance name mangling — just arguments, and V8 optimises them like any other local.

'use strict';

// ── the engine source, fetched ONCE per worker ──────────────────────────────────────────────
// Not once per universe: three universes in a worker would otherwise hold three copies of the
// same 1.77 MB string, which is exactly the kind of per-instance cost this change exists to
// remove. Keyed by URL and shared by every universe in this isolate. The promise is cached (not
// the text) so concurrent boots wait on one fetch rather than racing three.
const __engineSource = new Map();
function engineSource(url) {
  const key = url || 'engine.html';
  let p = __engineSource.get(key);
  if (!p) {
    p = fetch(key, { cache: 'no-store' }).then(r => r.text()).then(html => {
      const m = html.match(/<script>([\s\S]*)<\/script>/);
      if (!m) throw new Error('could not find <script> block in engine.html');
      return m[1];
    });
    __engineSource.set(key, p);
  }
  return p;
}

// The bridge appended to the engine's source. It runs INSIDE the engine's own function scope, so
// it can reach genome/tick/encodeGenome — `const` and `function` there do not leak otherwise.
// It hangs its API on `__inst`, the per-universe object passed in as the last parameter, so two
// universes in one isolate cannot overwrite each other's (this was `self.__api`, a global, and a
// global is exactly what a second universe in the same isolate breaks).
const BRIDGE =
  '\n;try{__inst.api={};' +
  // #384: the tick count this universe BOOTED with - its restored genome's T, read once here, at the end of the engine's body, before
  // the first tick... except that the engine's own boot ends init(); loop(); so one tick has run: hence totalTicks minus this session's
  // tick. slot-test matches it EXACTLY against each slot's saved T; nearest-tick matching cannot tell apart two universes whose clock
  // saves landed a tick apart.
  'try{__inst.bootT=(genome.totalTicks|0)-(tick|0);}catch(_b){__inst.bootT=null;}' +
  '__inst.api.exportFile=function(){try{return {data:JSON.stringify({type:"selection-genome",version:2,exportedAt:new Date().toISOString(),genome:encodeGenome(),mind:(typeof mindSerialize==="function")?mindSerialize():null},null,2),filename:"selection_gen"+genome.generation+"_t"+genome.totalTicks+".json"};}catch(e){return null;}};' +
  '__inst.api.importFile=function(txt){try{if(decodeGenome(txt)){' +
    // #296: a universe file carries its mind beside its genome; taken if it fits this engine
    'try{var _j=JSON.parse(txt);if(_j&&_j.mind&&typeof mindImport==="function")mindImport(_j.mind);}catch(_e){}' +
    'N=0;var n=Math.min(300,(W*H/3000)|0);for(var i=0;i<n;i++)addParticle(Math.random()*W,Math.random()*H,randomTendency(),false);saveGenome();return true;}}catch(e){}return false;};' +
  // #153 — THE RELAY. Two calls, both of which the sim already makes to itself on the wire.
  // pullMigrant builds the SAME packet networkBroadcast would have sent (buildMigrantPacket,
  // one source of truth) and stamps the SAME envelope (netPacket: real TAB_ID, real tick), but
  // hands it back instead of broadcasting it. feedPacket puts a packet through the sim's own
  // handleNetworkMessage — the same door every BroadcastChannel message comes through, so
  // validNetworkPayload, the queue limits, the peer bookkeeping and the tab===TAB_ID self-drop
  // all still apply. Nothing here can inject anything a peer could not have sent, because the
  // packet WAS built by a peer. The field uses these to point one universe's emigrants at one
  // recipient rather than at everybody.
  // #158: THE RELAY IS A ROUTER, NOT A SOURCE. #153's own comment said "all the field changes
  // is WHO HEARS IT" — and then skipped the gate that decides whether anything is said at all.
  // networkBroadcast emits only when Math.random() < genome.netMigrantRate. This pulled
  // unconditionally, once per second, so a universe that had evolved its rate to ZERO OR BELOW
  // was still being milked. Measured on the device: u4 had netMigrantRate -0.03363, meaning it
  // had stopped broadcasting entirely, and the relay kept taking a migrant out of it every
  // second and feeding it to the collective, which feeds material back to the others.
  // That is this code overriding a decision selection made — against the one standing rule this
  // project has ("the system needs to decide to turn them off, not me", #148) — and a plausible
  // route for one universe's collapse to circulate through the field.
  // Same coin, same gene. A silent universe now contributes nothing, which is what silence means.
  // The rate is PER TICK; the relay asks once per second. Gating naively on the same number
  // would make the relay fire 20-60x rarer than the universe's own broadcasting, which is a
  // throttle, not a translation. So ask the real question: "would you have broadcast at least
  // once since I last asked?" — one roll per elapsed tick, i.e. 1-(1-r)^dt. A rate at or below
  // zero gives zero however long the gap, which is the whole point.
  '__inst.lastPull=0;' +
  '__inst.api.pullMigrant=function(){try{' +
    'var r=+genome.netMigrantRate; if(!(r>0)){__inst.lastPull=tick;return null;}' +
    'var dt=tick-__inst.lastPull; __inst.lastPull=tick;' +
    'if(dt<1)dt=1; if(dt>600)dt=600;' +
    'if(!(Math.random()<1-Math.pow(1-Math.min(1,r),dt)))return null;' +
    'var d=buildMigrantPacket();return d?netPacket("migrant",d):null;}catch(e){return null;}};' +
  // #383 - WHAT THIS UNIVERSE HAS EVER BEEN PAID FOR, as the engine's own lifetime bitmap (tSeen, the one #369 saves), so a rig can
  // count new functions across a running field: the union over universes, not a sum that counts a migrant's function twice. Read off
  // arrays, nothing drawn or written. Also the switches a field rig must check are on (STORE_DEATH, REPL_CROWD_K, PROV_BIRTH, AIM).
  // #424: the tournament's two calls. tourney() reads this universe's lifetime count of new functions, its ticks and its switches (read,
  // not drawn); tourneySet() installs a switchboard the shell chose. Only meaningful under #tourney; harmless otherwise.
  '__inst.api.tourney=function(){try{return {on:(typeof tourneyOn==="function")?tourneyOn():false,total:genome.totalTicks|0,tick:tick,seen:(typeof tSeenN!=="undefined")?tSeenN:0,values:mechState().values};}catch(e){return {err:String(e&&e.message)};}};' +
  '__inst.api.tourneySet=function(v){try{if(!v||typeof v!=="object")return null;for(var q=0;q<MECH_DECLARED.length;q++){var nm=MECH_DECLARED[q];if(v[nm]===0||v[nm]===1)mechSet(nm,v[nm]);}return mechState().values;}catch(e){return {err:String(e&&e.message)};}};' +
  // #435: every liveness counter this universe has kept since its boot, read and copied, drawing nothing (field-liveness.js)
  '__inst.api.liveness=function(){try{var o={};if(typeof __liveness!=="undefined")for(var k in __liveness)o[k]=__liveness[k]|0;return {tick:tick,totalTicks:genome.totalTicks|0,c:o};}catch(e){return {err:String(e&&e.message)};}};' +
  '__inst.api.finish=function(){try{if(typeof loopFinish==="function")loopFinish();}catch(e){}};' +   // #791
  '__inst.api.mindMode=function(m){try{return (typeof mindSetMode==="function")?mindSetMode(m):null;}catch(e){return null;}};' +   // #448
  '__inst.api.seen=function(from,cap){try{if(typeof TASKS_ON==="undefined"||!TASKS_ON||!tSeen)return {off:true,tick:tick};' +
    'var al=0;for(var i=0;i<N;i++)if(palive[i])al++;var b="",in5=(typeof TASK_IN!=="undefined"&&TASK_IN===5);' +
    // #392: at five inputs a slot means nothing outside its universe, so the canonical truth tables of seen functions go instead (4 bytes each)
    // #438: an open world (TASK_OPEN) sends its record in order of first payment, with each function's grade and span beside it
    'var ox=(in5&&typeof TASK_OPEN!=="undefined"&&TASK_OPEN)?oExport(from|0,cap|0):null;' +   // #495: only the records from index from
    '' +
    'if(ox){b=ox.k;}else if(in5){var pa=[];for(var n=0;n<tSet5.length;n++){var Fk=tSet5[n];if(Fk)pa.push(String.fromCharCode(Fk&255,(Fk>>>8)&255,(Fk>>>16)&255,(Fk>>>24)&255));}b=pa.join("");}else ' +
    'for(var T=0;T<TASK_NF;T+=8){var x=0;for(var k=0;k<8;k++)if(tSeen[(T+k)*48])x|=1<<k;b+=String.fromCharCode(x);}' +
    'var chk={ground:(typeof TASK_GROUND!=="undefined")?+TASK_GROUND:null,cosmos:(typeof cosmosOn==="function")?+cosmosOn():null,motif:(typeof motifSelOn==="function")?+motifSelOn():null,' +
      'found:(typeof foundOn==="function")?+foundOn():null,prey:(typeof REPL_PREY!=="undefined")?+REPL_PREY:null,troph:(typeof TASK_TROPH!=="undefined")?TASK_TROPH:null,' +
      'mind:(typeof __mindLatch!=="undefined")?(__mindLatch===null?-1:(__mindLatch?1:0)):null,vari:(typeof TASK_VAR!=="undefined")?TASK_VAR:null};' +
    'var lf=null;if(typeof __cumBirths!=="undefined"){var sm=0,sn=0;if(typeof pE!=="undefined"&&pE)for(var q=0;q<N;q++)if(palive[q]){sm+=pE[q];sn++;}lf={b:__cumBirths,dP:__cumDP,dA:__cumDA,dE:deathsByEscape|0,bR:(typeof __liveness!=="undefined"&&__liveness["birth.refused"])|0,pN:__preyN,pD:Math.round(__preyDrain*1000)/1000,sM:sn?Math.round(sm/sn*10000)/10000:0,al:sn};}' +
    'var lw=null;if(typeof LAW_DECLARED!=="undefined"){lw={bec:BIRTH_ENERGY_COST,viable:LAW_VIABLE,prob:LAW_PROBATION,rate:LAW_RATE,trial:__lawTrial?[LAW_DECLARED[__lawTrial.idx]?LAW_DECLARED[__lawTrial.idx].name:__lawTrial.mech,+__lawTrial.from,+__lawTrial.to,__lawTrial.startTick|0,Math.round(__lawTrial.baseline||0)]:null,log:(__lawLog||[]).slice(-8),moved:{}};if(typeof __lawDefaults!=="undefined"&&__lawDefaults)for(var q2=0;q2<LAW_DECLARED.length;q2++){var r2=LAW_DECLARED[q2];try{var v2=+r2.get(),d2=__lawDefaults[r2.name];if(typeof d2==="number"&&isFinite(v2)&&Math.abs(v2-d2)>1e-9*Math.max(1,Math.abs(d2)))lw.moved[r2.name]=[+v2.toPrecision(4),+d2.toPrecision(4)];}catch(e){}}}' +
    'return {sv:{bt:(__inst.bootT==null)?-1:(__inst.bootT|0),q:__inst.popSeq|0,l:__inst.popLanded|0,lt:__inst.popLandT|0,ms:__inst.popLandMs|0,w:(typeof __saveWallN!=="undefined")?__saveWallN:0,busy:__inst.popBusy?1:0,fail:__inst.popFail|0,spared:__inst.popSpared|0,ferr:__inst.popErr,tk:(typeof genome!=="undefined"&&genome)?(genome.totalTicks|0):0},cs:(typeof copyStats==="function")?copyStats():null,law:lw,life:lf,ev:(typeof tEv!=="undefined")?{runs:tEv.runs|0,steps:Math.round(tEv.steps||0),capped:tEv.capped|0,outs:tEv.outs|0,paid:tEv.paid|0,full:tEv.full|0,gNew:tEv.gNew|0,refused:tEv.refused|0,income:Math.round(tEv.income||0),overflow:Math.round(tEv.overflow||0),zSum:Math.round(tEv.zSum||0),zN:tEv.zN|0,z255:tEv.z255|0,zLo:tEv.zLo|0,zQ:tEv.zQ|0,zRef:tEv.zRef|0,fUpd:tEv.fUpd|0,est:tEv.est|0,estD:tEv.estD|0,swaps:tEv.swaps|0,estA1:tEv.estA1|0,estA2:tEv.estA2|0,estA4:tEv.estA4|0,trivial:tEv.trivial|0,dirty:tEv.dirty|0,bN:tEv.bN|0,bH:tEv.bH|0,bdN:tEv.bdN|0,bdH:tEv.bdH|0,z8:tEv.z8|0,wN1:tEv.wN1|0,wD1:tEv.wD1|0,wN3:tEv.wN3|0,wD3:tEv.wD3|0,wN7:tEv.wN7|0,wD7:tEv.wD7|0,slots:(typeof tSlotN!=="undefined")?tSlotN:0}:null,open:ox?{n:ox.n,at:ox.at,z:btoa(ox.z),m:btoa(ox.m),win:ox.win,from:ox.from,to:ox.to,total:ox.total,shift:ox.shift}:null,in5:in5,arm:__inst.knobs||null,chk:chk,swb:(typeof switchboardOn==="function"&&switchboardOn())?mechState().values:null,ground:chk.ground,mig:(netStats.accepted|0),migA:(typeof __liveness!=="undefined"?(__liveness["network.migrantAccepted"]|0):-1),tick:tick,totalTicks:genome.totalTicks|0,bootT:__inst.bootT,pop:(typeof __popBoot!=="undefined")?__popBoot:null,alive:al,n:tSeenN,boot:tSeenBoot,b64:btoa(b),' +
      'sw:{glow:(typeof TASK_GLOW!=="undefined")?+TASK_GLOW:null,dilate:(typeof TIME_LOAD!=="undefined")?TIME_LOAD:null,storeDeath:(typeof STORE_DEATH!=="undefined")?+STORE_DEATH:null,crowdK:(typeof REPL_CROWD_K!=="undefined")?REPL_CROWD_K:null,' +
        'provBirth:(typeof provBirthOn==="function")?+provBirthOn():null,aim:(typeof aimOn==="function")?+aimOn():null,' +
        // #431: which mind this universe runs (learn, frozen, uniform; null before its first birth or with none), read from the object, never by calling the latch
        'mindMode:(typeof __mind!=="undefined"&&__mind)?__mind.MODE:null}};' +
  '}catch(e){return {err:String(e&&e.message)};}};' +
  // #396 - WHERE A FIELD UNIVERSE'S TIME GOES. Nothing is installed until a rig first asks; from then on loop and its largest
  // phases are timed with performance.now(), and the wall time between one loop ending and the next starting (the wait for this
  // worker's thread: its other universes, messages, timers) is kept as gap. Read-only for the world: no draw, no state touched.
  '__inst.api.phase=function(){try{if(!__inst.ph){var P=__inst.ph={t0:performance.now(),n:0,loop:0,gap:0,last:0,f:{}};' +
    'var WR=function(name,get,set){var g=get();if(typeof g!=="function")return;P.f[name]=0;set(function(){var a=performance.now();try{return g.apply(this,arguments);}finally{P.f[name]+=performance.now()-a;}});};' +
    'WR("render",function(){return render;},function(w){render=w;});' +
    'WR("processGrid",function(){return processGrid;},function(w){processGrid=w;});' +
    'WR("applyEntropy",function(){return applyEntropy;},function(w){applyEntropy=w;});' +
    'WR("updateParticles",function(){return updateParticles;},function(w){updateParticles=w;});' +
    'WR("applyNicheEconomy",function(){return applyNicheEconomy;},function(w){applyNicheEconomy=w;});' +
    // #421: the rest of loop's direct calls, so 'other' is no longer 44% of the tick. A name the engine lacks is skipped.
    // #605: the art renderer and the dashboard are drawn instead of render() whenever the art is wanted (every visible universe by default)
    'try{WR("renderArt",function(){return renderArt;},function(w){renderArt=w;});}catch(_e){}' +
    'try{WR("renderDashboard",function(){return renderDashboard;},function(w){renderDashboard=w;});}catch(_e){}' +
    'try{WR("replenish",function(){return replenish;},function(w){replenish=w;});}catch(_e){}' +
    'try{WR("compact",function(){return compact;},function(w){compact=w;});}catch(_e){}' +
    'try{WR("computeVisuals",function(){return computeVisuals;},function(w){computeVisuals=w;});}catch(_e){}' +
    'try{WR("executeSoloVM",function(){return executeSoloVM;},function(w){executeSoloVM=w;});}catch(_e){}' +
    'try{WR("taskTick",function(){return taskTick;},function(w){taskTick=w;});}catch(_e){}' +
    // #498: inside the solo VM, the open world's task functions (nested: their time is also in executeSoloVM's; oSz is recursive, so
    // its callers oSlot and groundNew are timed instead)
    'try{WR("taskOpN",function(){return taskOpN;},function(w){taskOpN=w;});}catch(_e){}' +
    'try{WR("oCanon",function(){return oCanon;},function(w){oCanon=w;});}catch(_e){}' +
    'try{WR("oHash",function(){return oHash;},function(w){oHash=w;});}catch(_e){}' +
    'try{WR("oKey",function(){return oKey;},function(w){oKey=w;});}catch(_e){}' +
    'try{WR("oSlot",function(){return oSlot;},function(w){oSlot=w;});}catch(_e){}' +
    'try{WR("groundNew",function(){return groundNew;},function(w){groundNew=w;});}catch(_e){}' +
    'try{WR("taskNeighbour",function(){return taskNeighbour;},function(w){taskNeighbour=w;});}catch(_e){}' +
    'try{WR("oKeepRegs",function(){return oKeepRegs;},function(w){oKeepRegs=w;});}catch(_e){}' +
    'try{WR("detectClusters",function(){return detectClusters;},function(w){detectClusters=w;});}catch(_e){}' +
    'try{WR("updateField",function(){return updateField;},function(w){updateField=w;});}catch(_e){}' +
    'try{WR("updateChannels",function(){return updateChannels;},function(w){updateChannels=w;});}catch(_e){}' +
    'try{WR("networkReceive",function(){return networkReceive;},function(w){networkReceive=w;});}catch(_e){}' +
    'try{WR("networkBroadcast",function(){return networkBroadcast;},function(w){networkBroadcast=w;});}catch(_e){}' +
    'try{WR("specComputeAgg",function(){return specComputeAgg;},function(w){specComputeAgg=w;});}catch(_e){}' +
    'try{WR("nicheOccupancy",function(){return nicheOccupancy;},function(w){nicheOccupancy=w;});}catch(_e){}' +
    'try{WR("levelCensus",function(){return levelCensus;},function(w){levelCensus=w;});}catch(_e){}' +
    'try{WR("trackClusterPersistence",function(){return trackClusterPersistence;},function(w){trackClusterPersistence=w;});}catch(_e){}' +
    'try{WR("updateCosmos",function(){return updateCosmos;},function(w){updateCosmos=w;});}catch(_e){}' +
    'try{WR("attemptFound",function(){return attemptFound;},function(w){attemptFound=w;});}catch(_e){}' +
    'try{WR("train",function(){return train;},function(w){train=w;});}catch(_e){}' +
    'try{WR("updateAttentionField",function(){return updateAttentionField;},function(w){updateAttentionField=w;});}catch(_e){}' +
    'try{WR("allocateWithinClusters",function(){return allocateWithinClusters;},function(w){allocateWithinClusters=w;});}catch(_e){}' +
    'try{WR("rebuildFieldLineageCache",function(){return rebuildFieldLineageCache;},function(w){rebuildFieldLineageCache=w;});}catch(_e){}' +
    'try{WR("decayNeighborModels",function(){return decayNeighborModels;},function(w){decayNeighborModels=w;});}catch(_e){}' +
    'try{WR("updateParticleReflex",function(){return updateParticleReflex;},function(w){updateParticleReflex=w;});}catch(_e){}' +
    'try{WR("updateClusterReflex",function(){return updateClusterReflex;},function(w){updateClusterReflex=w;});}catch(_e){}' +
    'try{WR("updateClusterCredit",function(){return updateClusterCredit;},function(w){updateClusterCredit=w;});}catch(_e){}' +
    'try{WR("updateHomeostatStack",function(){return updateHomeostatStack;},function(w){updateHomeostatStack=w;});}catch(_e){}' +
    'try{WR("updateBridges",function(){return updateBridges;},function(w){updateBridges=w;});}catch(_e){}' +
    'try{WR("applyRootForces",function(){return applyRootForces;},function(w){applyRootForces=w;});}catch(_e){}' +
    'try{WR("crowdTick",function(){return crowdTick;},function(w){crowdTick=w;});}catch(_e){}' +
    'try{WR("clusterDiversity",function(){return clusterDiversity;},function(w){clusterDiversity=w;});}catch(_e){}' +
    'var L=loop;loop=function(){var a=performance.now();if(P.last)P.gap+=a-P.last;try{return L.apply(this,arguments);}finally{var b=performance.now();P.loop+=b-a;P.n++;P.last=b;}};' +
    'return {installed:true,tick:tick};}' +
    'var P=__inst.ph,al=0;for(var i=0;i<N;i++)if(palive[i])al++;var o={ms:performance.now()-P.t0,n:P.n,loop:P.loop,gap:P.gap,alive:al,tick:tick,W:W,H:H,pace:(typeof __paceMs!=="undefined")?__paceMs:null,f:{}};for(var k in P.f)o.f[k]=P.f[k];if(typeof __artT!=="undefined"&&__artT)for(var k2 in __artT)o.f["art."+k2]=__artT[k2];return o;' +
  '}catch(e){return {err:String(e&&e.message)};}};' +
  '__inst.api.census=function(){var o={};try{' +
    'o.N=N;o.CAP=CAP;' +
    'var pg=0,pa=0,pl=0,pp=0;' +
    'for(var i=0;i<CAP;i++){var g=pGenome[i];if(!g)continue;pg++;' +
      'if(g.userAtoms)pa+=g.userAtoms.length;' +
      'if(g.opStacks){for(var k in g.opStacks)pl+=g.opStacks[k].length;}' +
      'if(g.boundOpcodes)pp+=g.boundOpcodes.length;}' +
    'o.pGenomes=pg;o.pAtomsTotal=pa;o.pChainLinks=pl;o.pBoundSlots=pp;' +
    'o.germAtoms=(genome.userAtoms||[]).length;' +
    'o.archive=(typeof genomeArchive!=="undefined"&&genomeArchive)?genomeArchive.length:-1;' +
    'o.eventLog=(genome.eventLog||[]).length;o.epochs=(genome.epochs||[]).length;' +
    'o.oeeSeen=(typeof __oeeSeen!=="undefined"&&__oeeSeen)?__oeeSeen.size:-1;' +
    'o.oeeLast=(typeof __oeeLastUses!=="undefined"&&__oeeLastUses)?__oeeLastUses.size:-1;' +
    'o.uaCode=(typeof __uaCode!=="undefined")?__uaCode.size:-1;' +
    'o.exprUses=(typeof __atomExprUses!=="undefined")?__atomExprUses.size:-1;' +
    'o.exprContrib=(typeof __atomExprContrib!=="undefined")?__atomExprContrib.size:-1;' +
    'o.exprCredit=(typeof __atomExprCredit!=="undefined")?__atomExprCredit.size:-1;' +
    'o.clusters=(typeof clusters!=="undefined"&&clusters)?clusters.length:-1;' +
    'o.peers=(typeof peerLastSeen!=="undefined")?Object.keys(peerLastSeen).length:-1;' +
    'o.ticks=genome.totalTicks|0;' +
  '}catch(e){o.err=String(e&&e.message);}return o;};' +
  // #368 - THE POPULATION'S ROUTE OUT. The engine encodes its living population beside each autosaved genome only when
  // __popHook is set, and only this bridge sets it: under node and on a standalone page nothing is encoded. The snapshot is
  // megabytes, so it does not go through the localStorage shim; the shell keeps it in IndexedDB under this universe's slot.
  // #414: with a store key from the shell, the snapshot is gzipped and stored HERE, so megabytes never cross the page's main thread.
  'try{__popHook=function(s,e){if(__inst.halted)return;if(s===null){__inst.popFail=(__inst.popFail|0)+1;__inst.popErr=String(e).slice(0,120);__inst.recOut=null;__inst.genomeFlush(true);return;}try{if(__inst.popEnc){var _t=Date.now()+__inst.popEnc;while(Date.now()<_t){}}var _g=__inst.genomeFlush(true);try{__inst.popTk=(typeof genome!=="undefined"&&genome)?(genome.totalTicks|0):0;}catch(_e){}if(__inst.pkey&&__inst.popSave)__inst.popSave(s,_g);else __inst.post({type:"pop",value:s});}catch(_e){}};}catch(_e){}' +
  '__inst.api.setGene=function(k,v){try{if(typeof genome[k]!=="number"||typeof v!=="number")return false;genome[k]=v;return true;}catch(e){return false;}};' +
  // #164: set this universe's PACE live, without touching its hash. The hash route would work — the
  // engine re-reads pace on hashchange — but the hash is the CREATURE's (#cleanart, #turbo, and
  // whatever saveGenome has overwritten it with by the first autosave), and the field has no
  // business rewriting it to say something about the viewer. PACE is a plain `let` in the engine's
  // scope and the bridge runs in that scope, so this assigns the real one.
  '__inst.api.setPace=function(ms){try{var v=+ms;if(!isFinite(v))return false;PACE=Math.max(0,Math.min(5000,v|0));return true;}catch(e){return false;}};' +
  '__inst.api.feedPacket=function(p){try{handleNetworkMessage(p);return true;}catch(e){return false;}};' +
  // #367 - ONE ROW OF THIS UNIVERSE'S HISTORY, for the shell to keep across reloads and the field to harvest. A harvest was a
  // snapshot (genome, ticks, population now) and could not say whether or when a world crashed. Read off counters and arrays,
  // nothing drawn or written. Cumulative counts are this session's (they restart at a reload; the shell marks reloads).
  // [ticks, minutes since 1970, alive, births, prey events, task income, sun income, payments, functions ever paid, functions
  //  paid for the first time since the last row (#369: both over the universe's life), exp(H) of income since the last row,
  //  carrying predation (155), carrying INPUT, mean age, deathThreshold germline / living mean, lifespanBias germline / living, metabolicCost germline / living]
  '__inst.api.tree=function(){try{return typeof askTree==="function"?askTree():null;}catch(e){return {err:String(e&&e.message)};}};' +   // #772
  '__inst.api.histRow=function(){try{var L=(typeof __liveness!=="undefined")?__liveness:{},on=(typeof TASKS_ON!=="undefined"&&TASKS_ON);' +
    'var al=0,pr=0,inp=0,ag=0,dt=0,lb=0,mc=0,ng=0;for(var i=0;i<N;i++){if(!palive[i])continue;al++;ag+=page[i];var p=pProg[i];' +
      'if(p)for(var q=0;q<p.length;q++){var o=p[q][0];if(o===155){pr++;break;}}' +
      'if(on&&p)for(var q2=0;q2<p.length;q2++){if(p[q2][0]===TASK_OP0){inp++;break;}}' +
      'var g=pGenome[i];if(g){dt+=+g.deathThreshold||0;lb+=+g.lifespanBias||0;mc+=+g.metabolicCost||0;ng++;}}' +
    // #369: fields 8 and 9 count over the UNIVERSE'S life (tSeen, carried by the population snapshot across reloads): functions it has
    // ever been paid for, and how many of those are new since the last row. Before #369 both were this session's, so a reload restarted
    // them and every function re-found after it read as new. A boot whose population was refused starts the count again, as before.
    // #908: a function's numbers lie in one record of 48 bytes: tN[T*12], tE[T*6], tSeen[T*48], TASK_SZ[T*48]
    'var fns=0,nf=0,H=0,tot=0;if(on){if(!__inst.hN)__inst.hN=new Uint32Array(TASK_NF),__inst.hE=new Float64Array(TASK_NF);' +
      'for(var T=0;T<TASK_NF;T++){if(tN[T*12]>0){fns++;if(__inst.hN[T]===0)nf++;}tot+=tE[T*6]-__inst.hE[T];}' +
      'if(typeof tSeenN!=="undefined"){if(__inst.hSeen===undefined)__inst.hSeen=tSeenBoot;fns=tSeenN;nf=tSeenN-__inst.hSeen;__inst.hSeen=tSeenN;}' +
      'if(tot>0)for(var T2=0;T2<TASK_NF;T2++){var x=tE[T2*6]-__inst.hE[T2];if(x>0){var qq=x/tot;H-=qq*Math.log(qq);}}' +
      'for(var T3=0;T3<TASK_NF;T3++){__inst.hN[T3]=tN[T3*12];__inst.hE[T3]=tE[T3*6];}}' +
    'var r=function(v,d){return +(+v).toFixed(d);};var m=function(v){return ng?+(v/ng).toPrecision(4):null;};' +
    'return [genome.totalTicks|0,Math.round(Date.now()/60000),al,L["repl.birth"]|0,L["repl.prey"]|0,on?r(tEv.income,0):0,on?r(tEv.sun,0):0,on?tEv.paid:0,' +
      'fns,nf,r(Math.exp(H),1),pr,inp,al?Math.round(ag/al):0,+(+genome.deathThreshold).toPrecision(4),m(dt),+(+genome.lifespanBias).toPrecision(4),m(lb),+(+genome.metabolicCost).toPrecision(4),m(mc)];' +
  '}catch(e){return null;}};' +
  // #363 - THE SCORE the shell plays when its sound is on: who was paid this epoch or the last, for which function, with which
  // published word (its 32 bits are the bar's 32 steps), where, and which functions were heard (a READ hit) - read off the TASKS
  // arrays, nothing drawn, nothing written, so a universe that is listened to runs the same as one that is not. Bounded: the 8
  // functions with the most payers and the 3 most read. TASKS off answers off.
  // #795: bar, bars - how many bars of the kinds' song are wanted, from which (none: from where this universe's age puts it); k is null where no kind has one
  '__inst.api.score=function(bar,bars){try{if(typeof TASKS_ON==="undefined"||!TASKS_ON)return {off:true,tick:tick};' +
    'var e=tEpoch,f={},r={},paid=0,alive=0;' +
    'for(var i=0;i<N;i++){if(!palive[i])continue;alive++;' +
      'if(tRE[i]>=e-1&&tRT[i]>=0)r[tRT[i]]=(r[tRT[i]]|0)+1;' +
      'var pe=tPE[i];if((pe!==e&&pe!==e-1)||tLastE[i]!==pe)continue;var K=tLastK[i];if(K<0)continue;paid++;' +
      'var o=f[K];if(!o)o=f[K]={n:0,w:(typeof tLastW==="function"?tLastW(i):tLast[i]>>>0),x:0,rd:0,cur:0};o.n++;o.x+=px[i];if(tRE[i]===pe)o.rd++;if(pe===e)o.cur++;}' +
    'var v=Object.keys(f).map(function(k){var o=f[k];return [+k,o.n,o.w,+(o.x/o.n/W).toFixed(3),TASK_SZ[+k*48],+(o.rd/o.n).toFixed(2)];})' +
      '.sort(function(a,b){return b[1]-a[1];}).slice(0,8);' +
    'var h=Object.keys(r).map(function(k){return [+k,r[k],TASK_SZ[+k*48]];}).sort(function(a,b){return b[1]-a[1];}).slice(0,3);' +
    'var k=null,b0=bar>=0?bar:(((genome.totalTicks|0)/50)|0)%2048;try{if(typeof askSong==="function"&&bars>0)k=askSong(b0,Math.min(8,bars));}catch(e2){}return {tick:tick,epoch:e,alive:alive,paid:paid,v:v,h:h,b:b0,k:k};}catch(err){return null;}};' +
  // A few numbers off the sim's own counters. The field is nine worlds behind worker
  // boundaries; without this the only way to know whether a relayed migrant LANDED was to
  // believe the relay's own bookkeeping, which counts sends, not arrivals. netStats and
  // __liveness are written by the engine on the receive side, so they are arrivals.
  '__inst.api.stat=function(){try{return {fn:(typeof tSeenN!=="undefined")?tSeenN:0,nin:(typeof TASK_OPEN!=="undefined"&&TASK_OPEN)?tNin:0,ask:(typeof ASK_ON!=="undefined"&&ASK_ON&&tEv.aHeld>=0)?[tEv.aHeld,tEv.aUni||tEv.aDone||0,tEv.aNI|0,tEv.kBig|0,tEv.kDead|0]:null,tick:tick,N:N,gen:genome.generation,totalTicks:genome.totalTicks|0,bootT:__inst.bootT,' +
    'peers:(typeof countPeers==="function"?countPeers():-1),' +
    // #253: whether this universe's switchboard is on (#prune), and its settings - read, not drawn.
    'swb:(typeof switchboardOn==="function"&&switchboardOn())?mechState():null,' +
    // #296: the primitive mind, if this universe has one (#mind) - its own counters, read, not drawn.
    'mind:(typeof mindReport==="function")?mindReport():null,' +
    // #314b: how much this universe is being watched, and what that has done to its form - read, not drawn.
    'form:(typeof __drawKept!=="undefined")?{present:+__attnPresent.toFixed(3),kept:__drawKept,reverted:__drawReverted,draw:genome.draw}:null,' +
    'recv:netStats.received,accepted:netStats.accepted,bad:netStats.bad,dropped:netStats.dropped,' +
    // #163: heritable packets refused because the sender's clock had run far ahead of ours. A
    // universe running at parity never sees this move; a paced one is meant to.
    'paced:(netStats.paced|0),' +
    // #167: report the universe's OWN pace and darkness, so the field can assert what it asked for
    // rather than infer it from a tick rate. A rate is noisy; a flag is not.
    'pace:(typeof PACE!=="undefined"?PACE|0:0),dark:(typeof DARK!=="undefined"?!!DARK:false),' +
    // #368: whether this boot restored a saved population, how many, or why not (null: there was no snapshot to try).
    'pop:(typeof __popBoot!=="undefined")?__popBoot:null,' +
    'migrantAccepted:(typeof __liveness!=="undefined"?(__liveness["network.migrantAccepted"]|0):-1),' +
    'atoms:(genome.userAtoms||[]).length,' +
    // #157: the field needs to see a universe that is silently failing. The HUD is hidden in a
    // field by design, so this is the only channel that can carry it out.
    'errs:(typeof __loopErrors!=="undefined"?__loopErrors|0:0),' +
    'errMsg:(typeof __loopErrLast!=="undefined"?String(__loopErrLast||""):""),' +
    // A fingerprint of THIS universe's germline. Three continuously-drifting float genes; two
    // universes that share a genome share this string exactly, and two that merely resemble
    // each other do not. It is what tells "the collective fed them" apart from "the collective
    // overwrote them".
    'fp:[genome.mutationRate,genome.netMigrantRate,genome.netPlasmidRate].map(function(v){return (+v||0).toPrecision(12);}).join("/")' +
    '};}catch(e){return null;}};' +
  '}catch(_){}';

// The names the engine's own scope will see. Order must match the argument list in boot().
// These SHADOW the worker globals for the length of the engine's function body, which is what
// gives each universe in a shared isolate its own DOM. Verified against engine.html: none of
// these is also declared at the engine's top level (that would be a redeclaration SyntaxError),
// and the engine reads no bare global dimension any more (#162 rewired resize()).
const ENGINE_PARAMS = ['window', 'document', 'localStorage', 'location', 'history',
                       'requestAnimationFrame', 'cancelAnimationFrame',
                       'addEventListener', 'removeEventListener', '__inst'];

// ── ONE UNIVERSE ────────────────────────────────────────────────────────────────────────────
// Everything that used to be a module-level singleton lives here instead, one per connection.
function Universe(post) {
  this.post = post;
  this.started = false;
  this.canvas = null;
  this.api = null;
  // #150: LISTS, not single slots. This was `handlers[ev] = fn`, so every addEventListener for an
  // event name SILENTLY REPLACED the one before it and only the last registration survived.
  // engine.html registers FOUR hashchange listeners (the clean-art latch, the turbo reader, the
  // metabolism panel and the diary) and two click listeners, so in worker mode three of the four
  // were simply gone — which is why turning a universe's HUD back on did nothing: the latch's
  // listener had been overwritten by the diary's. A shim that quietly drops listeners is worse
  // than one that has none, because everything still appears to register.
  this.handlers = { window: {}, document: {} };
  this.lsStore = Object.create(null);
  this.env = null;
}

function addHandler(bag, ev, fn) { (bag[ev] || (bag[ev] = [])).push(fn); }
function removeHandler(bag, ev, fn) {
  const a = bag[ev]; if (!a) return;
  if (!fn) { delete bag[ev]; return; }
  const i = a.indexOf(fn); if (i >= 0) a.splice(i, 1);
}

// dispatch a synthetic input event to whichever handler the sim registered — it may have used
// document.addEventListener OR window.addEventListener for a given event, so try both.
Universe.prototype.dispatchInput = function (ev, detail) {
  const e = Object.assign({ preventDefault() {}, stopPropagation() {}, target: this.canvas }, detail);
  const seen = [];
  const run = (list) => { if (!list) return;
    for (const fn of list.slice()) {           // slice: a handler may register or remove another
      if (seen.indexOf(fn) >= 0) continue;     // the same function on both window and document fires once
      seen.push(fn);
      try { fn(e); } catch (_) {}
    } };
  run(this.handlers.document[ev]);
  run(this.handlers.window[ev]);
};

// ── the shim: everything the sim script touches at load/run time that a worker lacks ──
// Built per universe and handed to the engine as arguments rather than installed on the global.
Universe.prototype.buildEnv = function (initHash, dpr) {
  const inst = this;
  const off = this.canvas;

  // The display canvas element ('c'). OffscreenCanvas already supports getContext('2d'),
  // width/height. We patch on the few DOM-ish methods the sim expects on a canvas element.
  off.addEventListener = () => {};
  off.removeEventListener = () => {};
  off.style = {};
  off.getBoundingClientRect = () => ({ left: 0, top: 0, right: off.width, bottom: off.height, width: off.width, height: off.height });

  // A generic stub element for the handful of non-canvas DOM ids the sim reads
  // ('gen' status, save/load buttons, a <style>). These are UI chrome; on the worker
  // path the main thread owns them, so here they are inert (but must not throw).
  function stubEl(id) {
    const el = {
      id, _text: '', style: {},
      addEventListener() {}, removeEventListener() {}, appendChild() {}, removeChild() {},
      setAttribute() {}, click() {}, remove() {},
      classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
      get textContent() { return this._text; },
      // 'gen' is the status line ("booting…", stats). Forward it to the page.
      set textContent(v) { this._text = v; if (id === 'gen') { try { inst.post({ type: 'status', text: String(v) }); } catch (_) {} } },
      get value() { return ''; }, set value(_) {},
      get files() { return []; },
    };
    return el;
  }
  const els = { c: off };

  const addEventListener = (ev, fn) => { addHandler(inst.handlers.window, ev, fn); };
  const removeEventListener = (ev, fn) => { removeHandler(inst.handlers.window, ev, fn); };

  const documentShim = {
    getElementById(id) { return els[id] || (els[id] = (id === 'c' ? off : stubEl(id))); },
    createElement() { return stubEl('_created'); },
    querySelector() { return null },
    addEventListener(ev, fn) { addHandler(inst.handlers.document, ev, fn); },
    removeEventListener(ev, fn) { removeHandler(inst.handlers.document, ev, fn); },
    head: stubEl('head'), body: stubEl('body'),
    get hidden() { return false; },     // worker never "hidden"; main drives visibility if needed
  };

  // localStorage shim. getItem is synchronous and the boot reads the saved genome immediately,
  // so the store is PRE-POPULATED from the main thread before the sim code runs (see onInit).
  // Writes are forwarded to the shell that owns this universe, which owns the real localStorage.
  const localStorageShim = {
    getItem(k) { return k in inst.lsStore ? inst.lsStore[k] : null; },
    // #418: THE GENOME IS HELD HERE UNTIL ITS SNAPSHOT IS ON ITS WAY. The engine writes the genome, then encodes the whole
    // population (200 ms for 1,600 creatures in node, more on a worker shared by eight universes) and only then hands the snapshot
    // to the hook. Posted at once, the genome reached the shell before the snapshot's 'pending', the shell's 250 ms wait ran out,
    // and the genome was written ahead of its snapshot; a reload then refused the snapshot (#418: 23 of 31 and 30 of 31 universes
    // in two fields). So the genome waits in the worker: the snapshot hook posts it immediately before 'pending', and a microtask
    // posts it alone if no snapshot follows in the same turn (an extinction, a loaded file).
    setItem(k, v) { inst.lsStore[k] = String(v); if (inst.halted) return;
      if (k === 'selection_genome') { inst.gHeld = String(v); if (!inst.gHeldQ) { inst.gHeldQ = true; Promise.resolve().then(() => { inst.gHeldQ = false; inst.genomeFlush(); }); } return; }
      try { inst.post({ type: 'persist', key: k, value: String(v) }); } catch (_) {} },
    removeItem(k) { delete inst.lsStore[k]; if (k === 'selection_genome') inst.genomeFlush(); try { inst.post({ type: 'persist', key: k, value: null }); } catch (_) {} },
  };

  // location.hash carries options (e.g. #turbo=N). Mirror the shell's hash. A plain mutable
  // object now: #150 needed Object.defineProperty because location was on the global and globals
  // are not writable; a per-universe object just takes an assignment, and two universes in one
  // isolate can hold DIFFERENT hashes, which the global version could not express at all.
  const locationShim = { hash: initHash || '', pathname: '/', search: '', href: 'about:worker' };

  // history is absent in workers; the sim calls history.replaceState at boot. No-op it.
  const historyShim = { replaceState() {}, pushState() {} };

  // innerWidth/innerHeight are GETTERS off this universe's own canvas, so a resize can never
  // leave them stale and two universes never share a size.
  const windowShim = {
    addEventListener, removeEventListener,
    get innerWidth() { return off.width; },
    get innerHeight() { return off.height; },
    devicePixelRatio: dpr || 1,
    document: documentShim, localStorage: localStorageShim,
    location: locationShim, history: historyShim,
  };

  // rAF is absent in workers. Self-schedule as fast as the worker can while yielding to the
  // message queue between ticks (so input/persistence messages get processed). The sim runs
  // as fast as the device allows; the MAIN thread stays free regardless. With several universes
  // in one worker they interleave through this same queue — measured at slightly BETTER total
  // throughput than the same universes on separate workers, because nine workers on four cores
  // were oversubscribed.
  // A closed shell posts halt. The tick already queued still runs; the one after it does not.
  // BroadcastChannel lives in this worker and does not need the port, so without this a closed
  // field keeps founding into whatever page replaced it.
  const raf = (fn) => { if (inst.halted) return 0; return setTimeout(fn, 0); };
  const caf = (id) => clearTimeout(id);

  // performance, navigator, BroadcastChannel, fetch, IndexedDB all exist natively in workers, and
  // BroadcastChannel is deliberately NOT shimmed per universe: the network is meant to be shared.
  this.env = { window: windowShim, document: documentShim, localStorage: localStorageShim,
               location: locationShim, history: historyShim, raf, caf,
               addEventListener, removeEventListener };
  return this.env;
};

Universe.prototype.boot = async function (d) {
  if (this.started) return;
  this.started = true;
  // #414: where this universe's population snapshot lives (IndexedDB 'selection_pop', store 'pop'), so the worker writes it itself
  this.pkey = (typeof d.pkey === 'string' && d.pkey && typeof indexedDB !== 'undefined' && typeof CompressionStream !== 'undefined') ? d.pkey : null;
  this.recBin = this.pkey !== null; this.popCut = this.pkey !== null; /* #766: the engine hands a snapshot over in pieces of a few million characters */ this.recOut = null;   // #502: the engine hands its record over as typed arrays (oSave)
  this.popRec = (d.popRec && d.popRec.k) ? d.popRec : null;   // #502: the record stored beside the boot snapshot, read by oLoad
  this.popDelay = Math.max(0, Math.min(60000, d.poptest | 0)); this.popSeq = 0; this.popNext = null; this.popBusy = false;
  this.popEnc = Math.max(0, Math.min(5000, d.popenc | 0));   // #418: a rig's slowed encode (pophold-test ENC): a busy wait inside the snapshot hook
  this.canvas = d.canvas;
  // pre-load the saved genome so the sim's synchronous boot read finds it
  if (d.genome) this.lsStore['selection_genome'] = d.genome;
  if (d.mind) this.lsStore['selection_mind'] = d.mind;   // #296: this universe's saved mind, read by the engine when its mind is born
  if (d.pop) this.lsStore['selection_pop'] = d.pop;     // #368: this universe's saved population, read once by the engine's init()
  if (+d.mem > 0) globalThis.__DEVMEM = +d.mem;   // #780
  const env = this.buildEnv(d.hash, d.dpr);
  try {
    const src = await engineSource(d.src);
    // Run the sim in a fresh function scope with this universe's shims as its arguments.
    // #407: per-universe engine knobs. A universe with knobs gets its OWN globalThis: an object whose prototype is the real one, with
    // the knobs as its own properties, passed to the engine as a parameter named globalThis. The engine reaches globalThis only for
    // its own __NAMES (checked: no native is called through it), some of them on every call (cosmosOn, foundOn, motifSelOn), so a
    // value set only around the boot would not hold. Whatever the engine writes there (the TASKS default fill) stays this universe's.
    // A universe without knobs is handed the real globalThis, exactly as before.
    const kn = {}; if (d.knobs && typeof d.knobs === 'object') for (const k in d.knobs) { const v = +d.knobs[k]; if (/^[A-Z_0-9]{1,32}$/.test(k) && Number.isFinite(v)) kn[k] = v; }
    this.knobs = Object.keys(kn).length ? kn : null;
    let G = globalThis; if (this.knobs) { G = Object.create(globalThis); for (const k in kn) G['__' + k] = kn[k]; }
    const fn = new Function(...ENGINE_PARAMS, 'globalThis', src + BRIDGE);
    fn(env.window, env.document, env.localStorage, env.location, env.history,
       env.raf, env.caf, env.addEventListener, env.removeEventListener, this, G);
    delete this.lsStore['selection_pop'];   // #368: boot has read it (init runs inside fn); megabytes need not sit in the shim
    this.post({ type: 'ready' });
  } catch (err) {
    this.post({ type: 'error', message: 'sim load failed: ' + (err && err.message), stack: err && err.stack ? String(err.stack).slice(0, 800) : '' });
  }
};

// ═══ #414 — THE SNAPSHOT IS STORED BY THE WORKER ══════════════════════════════════════════════════════════════════════════
// #413 measured the save path on the page: every autosave posted a multi-megabyte snapshot to the shell, which received, gzipped and
// stored it on the main thread, for 31 universes every one to two minutes - 13-15% of the thread that answers clicks, growing as the
// lifetime record inside the snapshot grows. Workers have IndexedDB and CompressionStream, so the worker does it. The shell hears only
// {pop, pending: n} (in the same turn as the genome, so it holds that genome, #409) and {pop, landed: n} when snapshot n is stored,
// and writes the genome then. A snapshot that arrives while one is being written replaces the one waiting; only the newest lands.
// On any failure the snapshot goes to the shell as before, so nothing is lost. The world is untouched.
let __popDbP = null;
function popDb() {
  if (__popDbP) return __popDbP;
  __popDbP = new Promise((res, rej) => { try { const r = indexedDB.open('selection_pop', 1);
    r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (_) {} };
    r.onsuccess = () => { const db = r.result; db.onversionchange = () => { try { db.close(); } catch (_) {} __popDbP = null; }; res(db); };   // a field reset deletes the database
    r.onerror = () => { __popDbP = null; rej(r.error); }; r.onblocked = () => { __popDbP = null; rej(new Error('blocked')); };
  } catch (e) { __popDbP = null; rej(e); } });
  return __popDbP;
}
let __spDbP = null;   // #771
function spareDb() {
  if (__spDbP) return __spDbP;
  __spDbP = new Promise((res, rej) => { try { const r = indexedDB.open('selection_spare', 1);
    r.onupgradeneeded = () => { try { r.result.createObjectStore('pop'); } catch (_) {} };
    r.onsuccess = () => { const db = r.result; db.onversionchange = () => { try { db.close(); } catch (_) {} __spDbP = null; }; res(db); };
    r.onerror = () => { __spDbP = null; rej(r.error); }; r.onblocked = () => { __spDbP = null; rej(new Error('blocked')); };
  } catch (e) { __spDbP = null; rej(e); } });
  return __spDbP;
}
// #418: post the genome the engine wrote in this turn (held by the localStorage shim), if any.
/* #723: snap says that this genome's snapshot is on its way, so the shell need not guess it from a clock */
Universe.prototype.genomeFlush = function (snap) { if (this.gHeld === null || this.gHeld === undefined) return null; const v = this.gHeld; this.gHeld = null;
  if (this.halted) return v; try { this.post({ type: 'persist', key: 'selection_genome', value: v, snap: snap === true }); } catch (_) {} return v; };   // #426: and returns it
Universe.prototype.popSave = function (s, g) {   // #426: g is the genome this snapshot was taken beside
  const seq = ++this.popSeq; this.post({ type: 'pop', pending: seq });
  const rec = this.recOut; this.recOut = null;   // #502: set by oSave during the encode that produced s
  this.popNext = { s, seq, g: (typeof g === 'string') ? g : null, rec, tk: this.popTk | 0, at: Date.now() };   /* #633: tk, at for the save counters */ if (!this.popBusy) this.popDrain();
};
Universe.prototype.popDrain = async function () {
  while (this.popNext && !this.halted) {
    const job = this.popNext; this.popNext = null; this.popBusy = true; let blob = null;
    try {
      if (this.popDelay) await new Promise(r => setTimeout(r, this.popDelay));   // a rig's slowed write (pophold-test)
      /* #633: compressed as ONE chunk. Blob.stream() fed the gzip in pieces, each waiting for the engine's tick to yield (a mature tick is
         a second or more); one chunk needs about a third of the yields. The stored bytes are the same format (a gzip Blob). */
      blob = await (async () => { const cs = new CompressionStream('gzip'), w = cs.writable.getWriter(); 
        /* #766: a grown snapshot is 40 million characters and comes in pieces; each is turned into bytes when the one before it has been taken in, and let go of, so the whole text and its bytes never stand side by side */
        const cut = Array.isArray(job.s) ? job.s : [job.s], E = new TextEncoder(), put = (async () => { for (let q = 0; q < cut.length; q++) { await w.ready; w.write(E.encode(cut[q])).catch(() => {}); if (cut.length > 1) cut[q] = null; } await w.close(); })(); put.catch(() => {});
        const rd = cs.readable.getReader(), ch = []; for (;;) { const { done, value } = await rd.read(); if (done) break; ch.push(value); } await put; return new Blob(ch); })();
      const db = await popDb();
      await new Promise((res, rej) => { try { const tx = db.transaction('pop', 'readwrite'); tx.objectStore('pop').put(job.rec ? { g: job.g, b: blob, rk: job.rec.k, rz: job.rec.z, rm: job.rec.m } : (job.g ? { g: job.g, b: blob } : blob), this.pkey);   /* #426: one record, one write: a hard kill keeps both or neither */ tx.oncomplete = res; tx.onerror = () => rej(tx.error); tx.onabort = () => rej(tx.error);
        /* #633: commit NOW. Left to auto-commit, the transaction held the store until this worker yielded and took its success event, and
           every universe writes the same store, so 27 saves queued behind each other's ticks: a save took 2-6 minutes to land in a mature
           field and a reload lost up to a quarter of an hour. */ if (tx.commit) tx.commit(); } catch (e) { rej(e); } });
      this.popLanded = (this.popLanded | 0) + 1; this.popLandT = job.tk; this.popLandMs = Date.now() - job.at;   /* #633 */
      if (!this.halted) this.post({ type: 'pop', landed: job.seq });
      /* #771: every fifth stored snapshot, the third first, goes into a second database too (see universe.html); a failure here costs nothing but the spare */
      if (this.popLanded % 5 === 3 && !this.halted) try { const sd = await spareDb(); await new Promise((res, rej) => { try { const tx = sd.transaction('pop', 'readwrite'); tx.objectStore('pop').put(job.rec ? { g: job.g, b: blob, rk: job.rec.k, rz: job.rec.z, rm: job.rec.m } : (job.g ? { g: job.g, b: blob } : blob), this.pkey); tx.oncomplete = res; tx.onerror = () => rej(tx.error); tx.onabort = () => rej(tx.error); if (tx.commit) tx.commit(); } catch (e) { rej(e); } }); this.popSpared = (this.popSpared | 0) + 1; } catch (_) {}
    } catch (e) {
      /* the old path: the shell stores it. #766: pieces already let go of are read back from the packed copy, if it got that far; if not, this snapshot is lost and the last stored pair stands */
      let v = Array.isArray(job.s) ? (job.s.includes(null) ? null : job.s.join('')) : job.s; if (v === null && blob !== null) try { v = await new Response(blob.stream().pipeThrough(new DecompressionStream('gzip'))).text(); } catch (_) {}
      if (!this.halted && v !== null) this.post({ type: 'pop', value: v, seq: job.seq });
    }
    this.popBusy = false;
  }
};

Universe.prototype.handle = function (d) {
  const inst = this;
  const api = () => inst.api;
  // #791: a tick may be standing half done (the engine lets go in the middle of it so that its picture can be shown). Whatever is
  // asked of the universe is asked between two ticks, as before: the rest of the tick runs now. A pointer moving needs no such care.
  if (d.type !== 'input' && this.api && this.api.finish) this.api.finish();

  if (d.type === 'init') { this.boot(d); return; }
  if (d.type === 'halt') {
    this.halted = true;
    // #240: cancel every outstanding scheduleNext handle (watchdog can stack a second while PACE>3s).
    const hs = this.__schedHandles || [];
    this.__schedHandles = [];
    for (let i = 0; i < hs.length; i++) {
      const h = hs[i];
      try { (h.raf && this.env ? this.env.caf : clearTimeout)(h.id); } catch (_) {}
    }
    return;
  }

  if (d.type === 'resize') {
    if (this.canvas) { this.canvas.width = d.w; this.canvas.height = d.h; }
    this.dispatchInput('resize', {});
    return;
  }

  if (d.type === 'input') { this.dispatchInput(d.event, d.detail || {}); return; }

  // #150 — A LIVE HASH. The hash was sent once at init and never again, so anything the engine
  // gates on it (#cleanart, #turbo) was frozen at whatever the frame loaded with. The field needs
  // to turn a universe's instruments on and off while it runs, without a reload — a reload would
  // drop the lineage back to the shared localStorage slot, which is a DIFFERENT universe's genome.
  // Set this universe's own location.hash and then fire the engine's own captured hashchange
  // listener, so __cleanArt() and __readTurbo() re-read normally.
  if (d.type === 'hash') {
    if (this.env) this.env.location.hash = d.hash || '';
    this.dispatchInput('hashchange', {});
    return;
  }

  if (d.type === 'export') {
    let file = null; try { file = api() && api().exportFile ? api().exportFile() : null; } catch (_) {}
    this.post({ type: 'export', rid: d.rid, file });
    return;
  }

  if (d.type === 'import') {
    let ok = false; try { if (api() && api().importFile) ok = api().importFile(d.data); } catch (_) {}
    this.post({ type: 'import-result', rid: d.rid, ok });
    return;
  }

  // #153 — the collective relay. `pull` is a request/reply and carries the caller's rid back so a
  // reply can never be matched to the wrong ask; `feed` is fire-and-forget (a migrant that doesn't
  // arrive is a migrant that didn't arrive — the wire drops them too).
  if (d.type === 'pull') {
    let packet = null; try { packet = api() && api().pullMigrant ? api().pullMigrant() : null; } catch (_) {}
    this.post({ type: 'pulled', rid: d.rid, packet });
    return;
  }

  // #164 — THE FIELD ALLOCATES ITS OWN BUDGET. Fire and forget, like `feed`: a pace that does not
  // arrive is a universe still running at the speed it had, which is the safe direction to fail in.
  if (d.type === 'pace') {
    try { if (api() && api().setPace) api().setPace(d.ms); } catch (_) {}
    return;
  }

  if (d.type === 'feed') {
    try { if (api() && api().feedPacket) api().feedPacket(d.packet); } catch (_) {}
    return;
  }

  // #158: set one numeric gene, so a rig can DRIVE the silence case instead of waiting ~100,000
  // ticks for a universe to evolve into it (#143: rarity is not safety). Numeric scalars only.
  if (d.type === 'setgene') {
    let ok = false;
    try { if (api() && api().setGene) ok = api().setGene(d.gene, d.value); } catch (_) {}
    this.post({ type: 'setgene-result', rid: d.rid, ok });
    return;
  }

  // Diagnostic: this worker's own memory. There is no way to read a worker's isolate from the page,
  // and the field's memory had been hypothesised about repeatedly and measured never.
  // performance.memory is NOT available in a Worker — it is a Chrome main-thread-only extension, and
  // the first version of this hook used it and silently returned null for every universe. The
  // standard API that DOES work here is measureUserAgentSpecificMemory(), which is async and needs a
  // secure context; it reports the whole isolate including detached objects. Note that with #162 an
  // isolate may now hold SEVERAL universes, so this is a per-WORKER number, not a per-universe one.
  if (d.type === 'heap') {
    const reply = (h, how) => { try { inst.post({ type:'heap-result', rid:d.rid, heap:h, how }); }catch(_){} };
    try {
      if (typeof performance !== 'undefined' && performance.measureUserAgentSpecificMemory) {
        performance.measureUserAgentSpecificMemory()
          .then(r => reply({ bytes:r.bytes, mb:Math.round(r.bytes/1048576) }, 'measureUserAgentSpecificMemory'))
          .catch(e => reply(null, 'measure failed: '+((e&&e.message)||e)));
        return;
      }
    } catch (_) {}
    reply(null, 'no worker-visible memory API');
    return;
  }

  // Diagnostic: force a collection in THIS worker's isolate, when the browser was launched with
  // --js-flags=--expose-gc. The question it answers cannot be answered any other way: is the field's
  // memory LIVE DATA or UNCOLLECTED GARBAGE? Measure RSS, collect everywhere, measure again. It
  // held, which is what pointed at heap slack rather than at anything the simulation owns.
  if (d.type === 'gc') {
    let ran = false;
    try { if (typeof gc === 'function') { gc(); ran = true; } } catch (_) {}
    this.post({ type: 'gc-result', rid: d.rid, ran });
    return;
  }

  // Diagnostic: COUNT THE LIVE STRUCTURES. Forced collection freed nothing, so the question was
  // which live objects were growing — and four hypotheses about that had already been wrong. The
  // counts came back tiny, which is half of how #162 was found.
  // #383: the lifetime paid-for bitmap - read-only, request/reply like stat
  if (d.type === 'phase') {
    let r = null; try { r = api() && api().phase ? api().phase() : null; } catch (e) { r = { err:String(e&&e.message) }; }
    this.post({ type: 'phase-result', rid: d.rid, phase: r });
    return;
  }
  if (d.type === 'tourney') {   // #424
    let r = null; try { r = api() && api().tourney ? api().tourney() : null; } catch (e) { r = { err:String(e&&e.message) }; }
    this.post({ type: 'tourney-result', rid: d.rid, tour: r });
    return;
  }
  if (d.type === 'tourneyset') {   // #424
    let r = null; try { r = api() && api().tourneySet ? api().tourneySet(d.values) : null; } catch (e) { r = { err:String(e&&e.message) }; }
    this.post({ type: 'tourney-result', rid: d.rid, tour: r });
    return;
  }
  if (d.type === 'mindmode') {   // #448: read (m null) or set this universe's mind to learn or draw
    let r = null; try { r = api() && api().mindMode ? api().mindMode(d.m || null) : null; } catch (e) {}
    this.post({ type: 'mindmode-result', rid: d.rid, mode: r });
    return;
  }
  if (d.type === 'liveness') {   // #435
    let r = null; try { r = api() && api().liveness ? api().liveness() : null; } catch (e) { r = { err:String(e&&e.message) }; }
    this.post({ type: 'liveness-result', rid: d.rid, liveness: r });
    return;
  }
  if (d.type === 'seen') {
    let r = null; try { r = api() && api().seen ? api().seen(d.from | 0, d.cap | 0) : null; } catch (e) { r = { err:String(e&&e.message) }; }
    this.post({ type: 'seen-result', rid: d.rid, seen: r });
    return;
  }

  if (d.type === 'census') {
    let c = null;
    try { c = api() && api().census ? api().census() : null; } catch (e) { c = { err:String(e&&e.message) }; }
    this.post({ type: 'census-result', rid: d.rid, census: c });
    return;
  }

  // #363: the score for the shell's sound - read-only, request/reply like stat
  if (d.type === 'score') {
    let score = null; try { score = api() && api().score ? api().score(d.bar, d.bars) : null; } catch (_) {}
    this.post({ type: 'score', rid: d.rid, score });
    return;
  }

  // #772: what one skill was made from - read-only, request/reply like stat
  if (d.type === 'tree') {
    let tree = null; try { tree = api() && api().tree ? api().tree() : null; } catch (_) {}
    this.post({ type: 'tree', rid: d.rid, tree });
    return;
  }

  // #367: one row of history - read-only, request/reply like stat
  if (d.type === 'hist') {
    let row = null; try { row = api() && api().histRow ? api().histRow() : null; } catch (_) {}
    this.post({ type: 'hist', rid: d.rid, row });
    return;
  }

  if (d.type === 'stat') {
    let stat = null; try { stat = api() && api().stat ? api().stat() : null; } catch (_) {}
    this.post({ type: 'stat', rid: d.rid, stat });
    return;
  }
};

// ── CONNECTIONS ─────────────────────────────────────────────────────────────────────────────
// A SharedWorker gets one `connect` event per shell and hosts one universe per port. A dedicated
// Worker has exactly one implicit connection, and is what a browser without SharedWorker falls
// back to — that path is byte-for-byte the old behaviour: one worker, one universe.
const __universes = [];

function attach(post) {
  const u = new Universe(post);
  __universes.push(u);
  return u;
}

// Surface any error as text, so a phone user sees a message instead of a silent black screen.
// An isolate-level error cannot be attributed to one universe, so every shell on this worker
// hears it; a shell that is fine will simply show a message about a sibling, which is far better
// than the one that broke going dark with no explanation.
self.onerror = (msg, src, line, col, err) => {
  const m = { type: 'error', message: String(msg), line, stack: err && err.stack ? String(err.stack).slice(0, 800) : '' };
  for (const u of __universes) { try { u.post(m); } catch (_) {} }
  return false;
};

if (typeof SharedWorkerGlobalScope !== 'undefined' && self instanceof SharedWorkerGlobalScope) {
  self.onconnect = (e) => {
    const port = e.ports[0];
    const u = attach((m) => port.postMessage(m));
    port.onmessage = (ev) => { try { u.handle(ev.data || {}); } catch (err) {
      try { port.postMessage({ type: 'error', message: 'worker: ' + (err && err.message) }); } catch (_) {} } };
    port.start();
  };
} else {
  const u = attach((m) => self.postMessage(m));
  self.addEventListener('message', (e) => { u.handle(e.data || {}); });
}
