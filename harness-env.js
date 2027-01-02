// Shared headless browser-API stubs for the small test rigs. The big harnesses each carry their
// own copy inline; this exists so new checks do not have to paste 20 lines of shims to boot the sim.
// #250: LET V8 OPTIMISE THE VM. vmStep (#231's one dispatch for four machines) is far over V8's default
// --max-optimized-bytecode-size (61,440), so TurboFan never touches it: every instruction every creature runs
// went through the baseline tier, and a profile put ~70% of each tick there. Raising the limit before the
// engine is compiled makes the same run 2-3x faster with byte-identical output (hash series compared on
// seeds 5, 1-3). It changes WHEN code is compiled, never WHAT it computes: JS arithmetic is IEEE double in
// every tier. NO_V8OPT=1 turns it off for an A/B. Loaded by every node rig that boots the engine except
// sim.worker.js, which is the browser's worker - Chrome keeps the default, so the FIELD still runs slow.
if(!process.env.NO_V8OPT){ try{ require('v8').setFlagsFromString('--max-optimized-bytecode-size=2000000'); }catch(_){} }
module.exports=function(g){
function selfProxy(){const f=function(){return p};const p=new Proxy(f,{get(_t,k){if(k===Symbol.toPrimitive)return()=>0;if(k==='width'||k==='height')return 0;if(k==='data')return new Uint8ClampedArray(4);return p},apply(){return p}});return p}
const CTX=selfProxy();
function makeEl(){return{getContext:()=>CTX,addEventListener(){},removeEventListener(){},set onclick(_){},set onchange(_){},click(){},appendChild(){},removeChild(){},remove(){},setAttribute(){},classList:{add(){},remove(){},toggle(){},contains(){return false}},style:{},width:1280,height:720,_text:'',get textContent(){return this._text},set textContent(v){this._text=v}}}
const ELS={};
g.document={getElementById:id=>(ELS[id]||(ELS[id]=makeEl())),createElement:()=>makeEl(),querySelector:()=>null,addEventListener(){},removeEventListener(){},head:makeEl(),body:makeEl(),get hidden(){return false}};
g.window=g;g.addEventListener=()=>{};g.removeEventListener=()=>{};
g.location={hash:'',pathname:'/',search:'',href:'http://x/'};g.history={replaceState(){},pushState(){}};
g.localStorage={getItem:()=>null,setItem(){},removeItem(){}};
g.navigator={userAgent:'node',hardwareConcurrency:4,wakeLock:null};
g.BroadcastChannel=class{constructor(){}postMessage(){}addEventListener(){}close(){}set onmessage(_){}};
g.fetch=()=>new Promise(()=>{});g.devicePixelRatio=1;g.innerWidth=1280;g.innerHeight=720;
g.__DETERMINISTIC=1;   // #136: silence real-world signal (wall clock, device motion) — a seeded
                       // replay must not depend on what time of day it was run.
g.__detMs=0;g.performance={now:()=>g.__detMs};
let a=(parseInt(process.env.SEED||'1',10)|0)>>>0;
Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
g.requestAnimationFrame=()=>0;g.cancelAnimationFrame=()=>{};g.setTimeout=()=>0;g.clearTimeout=()=>{};g.setInterval=()=>0;g.clearInterval=()=>{};
console.error=()=>{};console.warn=()=>{};};

// Knob plumbing. The engine resolves every gate from globalThis.__NAME, never from process.env, so a
// knob with no explicit env line is unreachable from a harness — harness-strip.js states the rule
// outright: "a knob that cannot be turned off is not a control, so the plumbing goes in before any
// ablation claim does."
// #131's own repairs deliberately carry NO knob: selection already holds a finer dial on each (whether
// programs keep ops 232-235, genome.opnovStrength, genome.reachGain). Listing them here would have
// been worse than useless — an env var that silently does nothing is the same trap one level down.
// What is listed is the set that is genuinely dormant AND genuinely togglable.
// #215 added a gene (motifKeepBias) and its knob and did NOT list it here, which is the exact gap
// the paragraph above describes. It cost a bisect: substrate-test went red at TICKS=40 and the
// knob-off control that would have separated a real defect from a random-stream shift could not be
// run from a harness at all. Plumbed now.
// #216d: FOUND joins the list, and it is the oldest instance of this bug in the project.
// CLAUDE.md instructs every session to run the acceptance rig "with FOUND=0 as well as on".
// NOTHING read process.env.FOUND. The engine reads globalThis.__FOUND via foundOn() (engine.html
// 4662), FOUND was absent from this list, and substrate-test did not call applyKnobs at all until
// #216b. So FOUND=0 node substrate-test.js was byte-identical to node substrate-test.js, and every
// session that followed the front-page instruction ran the same thing twice believing it had a
// control. The rule this file states about harness knobs was being broken by the project's own
// setup instructions.
// #217d: CHEM joins the list AT THE SAME TIME as the gate it controls, which is the whole point of
// the paragraphs above. #215 shipped a gene and its knob and left this line alone, and it cost a
// bisect; FOUND sat unplumbed for the project's whole life while the front page told every session
// to use it as a control. A knob and its KNOBS entry are one change or they are a trap.
// #238: CHEM and CHEM_VERDICT leave the list in the same change that removes their gates -- the
// same rule read backwards: an entry with no gate behind it is a control that reads like one.
// #241: PEERINS gates the inscription bundle (spark writes, inscription networkSend, receive
// writes). #245: unset now means OFF, peerInsOn's default. PEERINS=1 turns the bundle on; either arm keeps
// the same draws.
// #249: six default-off arms had a gate in the engine and no entry here, so every applyKnobs rig
// (harness-establish among them) ran CHAR_DISP=1 as the control: CHAR_DISP, NICHE_LOCALTEND, NICHE_DRIFT,
// NICHE_CELLDRIFT, NICHE_BIOTIC, GROUP_PROBE. harness-oee reached them by its own env lines; nothing else did.
// #249: RQ_TRAIT, GRIP_SEED, CHAR_DISP, NICHE_LOCALTEND, NICHE_CELLDRIFT leave with their gates (deleted by the
// retire-or-prove rule); an entry with no gate behind it is a control that reads like one.
// #249d: GENO_PARASITE (its gate sat behind GENO_NFD_ON||, never reached) and NICHE_DRIFT (in the 1-D branch,
// deleted) leave with their gates.
// #253: SWITCHBOARD=1 is the lab's #prune; MECH_PACE=k multiplies the switch-proposal rate (rigs only).
// #255: LAWMUT=0 stops a world proposing laws for itself. The engine's comment has said "Force off with LAWMUT=0"
// since #183 and no line here read it, so every rig that set it ran with laws mutating - the FOUND trap again.
// #296: MIND=<percent> puts the primitive mind (#293) into the real engine: it learns from every parent and writes one
// instruction of a child with those odds. MIND_MODE 1 frozen, 2 uniform (the controls); MIND_SEED its own random stream.
// #431: MIND_MODE 3 draws its writes as a TASKS mutation does and is the default under TASKS; MIND_MODE=0 restores the learning mind there.
// #376: TASK_SHUFFLE=1 - every task payment feeds a random living creature, not the one that computed (the control for selection).
// #392: TASK_IN=5 - five-input functions (2^32, held in slots of a 131,072-slot table); default 4, byte-identical.
// #384: SAVE_WALL_MS=ms - save (genome, population, mind; no archive, no trim) after ms of the clock without one; browser 120000, node 0.
// #382: REPL_CROWD_K=K - under REPL, a birth costs BIRTH_ENERGY_COST x living/K (a density-dependent price; unset: fixed).
// #382: REPL_BIRTH_COSTM=n - under REPL, a birth costs n thousandths of store (default 250).
// #381: STORE_DEATH=1 - under REPL, amplitude no longer kills; a creature dies only of starvation (its store), age or escape.
// #378: COSMOS=0 COSMOS_LAW=0 - no child cosmos worlds are founded and none can propose a law (both readers default ON, ??1).
// #377: AIM_FLAT=1 - every creature gets the population mean aim payment instead of its own (the control for selection on aims).
// #377: LIVE_STACK=0 - the engine boots without its LIVE block (the old OEE stack: niche economy, cosmos, speciation, atom credit ...).
// #373: REPL_REFUGE=1 - predation may not take a prey's store below the price of a birth.
// #369: LATERAL_HERIT=1 makes op 225's lateral program copy heritable (it also becomes the genome's program).
// #350: TASKS=1 makes computation pay (implies REPL); TASK_CAPM pool cap per formula gate in thousandths, TASK_RATEM regrowth in
// thousandths, TASK_TROPHP the drain in percent, TASK_SUNP sunlight as a percent of REPL's, TASK_DRAWP percent of opcode draws that are logic ops.
// #397: TASK_GROUND=1 - a paid function is written into the ground cell and read back by a READ that finds no live neighbour.
module.exports.KNOBS = ['TASK_ASKEVEN','TASK_ASKFLIP','TNB_ALL','TASK_ASKNMB','TASK_ASKSLOW','TASK_ASKRN','TASK_ASKKEEP','TASK_ASKKIN','TASK_ASKKG','TASK_ASKKT','TASK_ASKKSH','TASK_ASKSIMD','TASK_ASKMERGE','TASK_ASKINSN','TASK_ASKMGL','TASK_ASKTRIES','TASK_ASKSIZE','TASK_ASKSIZW','TASK_ASKASZ','TASK_ASKNODES','TASK_ASKEVB','TASK_ASKOPENN','TASK_ASKDRIP','TASK_ASKPACE','TASK_ASKNMAX','TASK_ASKOPENQ','TASK_ASKREG','TASK_ASKERR','TASK_ASKNOISE','TASK_ASKPIN','TASK_ASKPAYN','TASK_ASKPOOL','TASK_ASKOPEN','TASK_ASKCAP','TASK_ASKNEARK','TASK_ASKPAIR','TASK_ASKTAIL','TASK_ASKLIST','LAW_FLOOR','PHOENIX_KILL','VIEW_FIT','TASK_ASKSEED','TASK_ASKRG','TASK_ASKMIG','TASK_ASKCHR','TASK_ASKONE','TASK_ASKHARD','TASK_ASKOLD','TASK_ASK','TASK_ASKSEX','TASK_ASKMU','TASK_ASKINS','TASK_ASKDEL','TASK_ASKDUP','TASK_ZREFUSE','TASK_ZTENT','TASK_PUBN','TASK_BPROBE','TASK_BPSH','TASK_WPROBE','FIELD_UPD','TASK_PUB','TASK_LOOPRD','TNB_MEMO','TASK_LOOP','TASK_RBFULL','TASK_KEEPSH','TASK_STEPX','TASK_FOUT2','PG_SKIPSAT','TNB_PRUNE','ART_BONDQ','TASK_ZSAMP','EST_SAVEMIN','TASK_NFL','TASK_LAZYR','ENTROPY_SCAN','TASK_LEAN0','LAW_TRIALSAVE', 'SUN_STORE', 'REPL_RANK', 'REPL_RANKT','TASK_OPENWFIX','TASK_GAMEM','TASK_GAMEH','TASK_GAMER','TASK_GAMEN','TASK_GAME','TASK_SEENMAX','TASK_KEEPREG','TASK_PAYS','TASK_EPOCHN','TASK_CORE','TASK_GNEW','TASK_OPEN','LIGHT_NEAR','TIME_LOAD','TASK_GLOW','TASK_ZREF','TASK_NMAX','TASK_OPENP','TASK_OPENW','TASK_N0','TASK_GROUND','TASK_IN','SAVE_WALL_MS','SAVE_WALL_TICKS','REPL_CROWD_K','REPL_BIRTH_COSTM','STORE_DEATH','COSMOS','COSMOS_LAW','AIM_FLAT','LIVE_STACK','TASK_SHUFFLE','REPL_REFUGE','LATERAL_HERIT','MEME_TRANSFER','MOTIF_SELECT','FOUND','LAW_PERSIST','MUTMAG','AIM','INHERIT','INHERIT_SD','RATION','PROV_BIRTH','RARE_BIRTH_K','OUTLIER_BIRTH_K','EXTINCT_UNDO','AIM_STILL','LAW_KCAP','PEERINS','SWITCHBOARD','MECH_PACE','GROUP_PROBE','GENE_DRAW','LAWMUT','SUN','REPL','REPL_INERT','REPL_ARMS','REPL_ATOMS','REPL_KEYD','REPL_SEX','REPL_ATOM_INERT','REPL_COST','REPL_FROZEN','MIND','MIND_MODE','MIND_SEED','TASKS','TASK_CAPM','TASK_RATEM','TASK_TROPHP','TASK_SUNP','TASK_DRAWP','TASK_FOUNDER','TASK_MUT','TASK_LEAN','TASK_TRICKLE','REPL_PREY'];
module.exports.applyKnobs = function(g){
  for (const kn of module.exports.KNOBS)
    if (process.env[kn] !== undefined) g['__'+kn] = parseFloat(process.env[kn]);   // #721: was parseInt, which read TASK_ASKMU=.8 as no number at all and left the default
};
