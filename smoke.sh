#!/usr/bin/env bash
# Boot every rig briefly against engine.html and report which ones still work.
#
# Why this exists: c0cef11 renamed the simulation file (index.html -> engine.html) and 17 of the 18
# rigs that name it kept loading the old path. Because the worker shell left behind at index.html
# still HAS a <script> block, they compiled and then failed later — "N is not defined", or a text
# patch reporting "0 times, expected 1", which reads as source drift rather than a bad path. Nothing
# in the repo noticed for four commits. A rig is only useful if something checks it still runs.
#
#   ./smoke.sh              quick pass (40 ticks each)
#   TICKS=400 ./smoke.sh    slower, exercises more of each rig
#   SLICE=2/3 ./smoke.sh    the second of three slices
set -u
cd "$(dirname "$0")"
TICKS="${TICKS:-40}"
pass=0; fail=0; failed=()

# oee-meter-test.js asserts the #131 meter semantics; the rest step the sim directly. harness-ablate/-ablate-bank shell out to harness-oee and
# harness-coupling-worker is a worker module, so all three are covered transitively.
RIGS=(oee-meter-test.js verb-test.js attention-test.js draw-attn-test.js worldsignal-test.js crossing-test.js crossing-report.js sense-test.js roundtrip-test.js inherit-test.js migrant-test.js noerror-test.js rarepath-test.js chain-test.js voice-test.js grammar-test.js substrate-test.js reach-test.js idle-test.js wire-test.js meter-test.js autosave-test.js codec-test.js browser-test.js collective-test.js pool-test.js pace-test.js layers-test.js phone-default-test.js slot-test.js mind-test.js sound-test.js history-test.js pop-test.js mind-persist-test.js grown-test.js persistence-test.js diary.js liveness-report.js harness.js harness-ab.js harness-oee.js harness-strip.js harness-clamp.js harness-stream.js
      harness-tie.js harness-gates.js harness-meta-ablate.js harness-saturation.js
      harness-atrophy-probe.js harness-coupling.js harness-coupling-asym.js
      harness-alien-ablate.js harness-ablate-reflex.js harness-reflex-leaf.js
      harness-bridge.js harness-attractor.js harness-strata.js harness-orphans.js
      harness-variance.js bench-pairs.js harness-opexec.js vm-equiv.js harness-novelty.js harness-openup.js harness-sweep.js harness-variant.js harness-nfdsat.js harness-lawedge.js harness-lawtrial.js lab/port/pophold-test.js lab/port/popfail-test.js lab/port/popspare-test.js lab/port/open-save-test.js lab/port/mindswitch-test.js)

# Most rigs take their budget from TICKS. A few define their own names and ignore it — pass those
# too, or the rig runs its real workload and the smoke pass just times out. (harness-coupling-asym
# matures a producer for 30,000 ticks before any peer joins; that is 45,000 ticks of work TICKS
# never touches, which is exactly how it "failed" the first smoke run.)
extra_env_for() {
  case "$1" in
    harness-coupling-asym.js) echo "MATURATION_TICKS=$TICKS COUPLE_TICKS=$TICKS FRESH_SEEDS=11" ;;
    harness-ablate-reflex.js) echo "CONC=1" ;;
    # harness-lawtrial.js installs one law trial and refuses to run without a row to install.
    harness-lawtrial.js) echo "ROW=METABOLIC_ENERGY_DRAW TO=hi" ;;
    # browser-test.js measures wall-clock seconds in a real browser, not ticks; the smoke pass gives
    # it a short window and it skips itself entirely when playwright-core is not installed.
    browser-test.js) echo "SECS=8" ;;
    # collective-test.js runs NINE universes and then RELOADS the page, so it needs enough wall-clock
    # for the relay to move a measurable number of migrants and for restoreCollective's 1200ms timer
    # to fire twice. Below about 20s the sink check has too few packets to be meaningful.
    collective-test.js) echo "SECS=22" ;;
    # pool-test.js opens four browser contexts (the pooled field, a SharedWorker-less browser, a
    # standalone universe, and a field it reloads three times). Each section's settle time scales
    # off SECS, so the smoke pass gets the whole shape in about a minute; run it bare for the full
    # 25-second-per-section version.
    pool-test.js) echo "SECS=14" ;;
    # pace-test.js boots two universes back to back and compares their tick counts; the assertion is
    # a rate, so it needs enough wall-clock either side of the pace floor to be meaningful.
    pace-test.js) echo "SECS=16" ;;
    # layers-test.js runs a 27-universe cube and then two more universes for the #dark comparison.
    # Every assertion is a ratio, so it needs enough wall-clock for the slowest layer (one tick per
    # 800ms) to accumulate something to compare.
    layers-test.js) echo "SECS=30" ;;
    lab/port/pophold-test.js) echo "SECS=150" ;;   # one autosave on the clock (at 2 minutes) is enough to see the write order
    # slot-test.js must wait for the engine's FIRST autosave, which is at tick 1800 — about 90
    # seconds at ~20 ticks/s. Below that there is nothing saved to restore and the rig would be
    # testing an empty store.
    slot-test.js) echo "SECS=150" ;;
    # mind-test.js (#296) opens three fields (#mind, #mind=40,mindmode=uniform, none) and reads every universe's mind
    # from its own stat(). 45 seconds gets the surface cells past 1,000 ticks, which is where it asks for activity.
    mind-test.js) echo "SECS=45" ;;
    # sound-test.js (#363) taps a standalone universe's sound on and lets it play 45 seconds of bars
    sound-test.js) echo "SECS=45" ;;
    # history-test.js (#367) waits for history rows twice (a universe, then a field to harvest)
    history-test.js) echo "SECS=60" ;;
    *) echo "" ;;
  esac
}

# Most rigs are well inside three minutes. A couple are not, and a rig that gets killed reports as
# broken — which is worse than a slow suite, because it looks like a real failure.
# #201: slot-test waits 150 seconds for the engine's first autosave (see above), then reloads the
# field, then opens a one-universe page to exercise the adoption path and gives the grown universe
# time to boot from cold. That is comfortably past 180 and it was passing standalone while the smoke
# pass called it dead.
timeout_for() {
  case "$1" in
    slot-test.js) echo 360 ;;
    mind-test.js) echo 300 ;;
    sound-test.js) echo 180 ;;
    history-test.js) echo 360 ;;
    # pop-test.js (#368) waits for a standalone universe's first autosave (tick 1,800), then reloads it twice. Alone: about 3 minutes.
    pop-test.js) echo 480 ;;
    mind-persist-test.js) echo 600 ;;   # waits for a universe's first autosave (tick 1,800), reloads twice, opens one universe   # three fields of 45 seconds each, plus boot and the stat round trips
    # grammar-test.js ignores TICKS. The live section is 6,000 engine ticks (LV.ran>=6000,
    # operators authored by the run itself) plus the descriptor sweep. Passing TICKS=40 does
    # not shorten it, and 180s kills a rig that passes. Alone on this machine: 325s, 79/0.
    # #221, on the previous box: 429s and 441s, both passes. 600s is that evidence plus margin,
    # not a blanket raise — every other rig stays at 180s.
    grammar-test.js) echo 600 ;;
    # autosave-test.js ignores TICKS for the same reason: the first save is tick 1800, then
    # 1,900 throwing ticks, then 1,100 of recovery. Shortening it drops the save the test
    # exists to see. Alone: 256s, 7/7. #221: 302s and 303s, both passes.
    autosave-test.js) echo 480 ;;
    # reach-test.js ignores TICKS for the live section: 6,000 loop() calls, written to cross
    # EPOCH_TICKS. Smoke at 180s is exit 124 with an empty log (stdout is block-buffered, so the
    # kill leaves nothing to read). Alone on this machine: 373s, 20/0. #231d already had it as
    # exit 124 inside the suite and 20/0 alone. 600s is that measurement plus the same margin
    # grammar got for the same 6,000-tick shape. The other rigs stay at 180s.
    reach-test.js) echo 600 ;;
    # layers-test.js (SECS=30) builds a 27-universe cube, harvests it and runs two more for #dark. #392's five-input default holds more
    # creatures, so every step is slower: alone 186s and 49/0, against main's four-input 141s. At the 180s default it was exit 124 inside
    # the suite. 300s is that measurement plus margin, for this rig only.
    layers-test.js) echo 300 ;;
    lab/port/pophold-test.js) echo 240 ;;
    lab/port/popfail-test.js) echo 180 ;;
    lab/port/popspare-test.js) echo 240 ;;
    lab/port/open-save-test.js) echo 900 ;;   # 6,000 ticks of its own, to pass an opening
    *) echo 180 ;;
  esac
}

# SLICE=k/n runs the k-th of n equal slices of the list (1-based), so a full pass fits the 30-minute limit on a background job as
# n launches with nothing else running. Unset runs everything.
if [ -n "${SLICE:-}" ]; then k=${SLICE%/*}; n=${SLICE#*/}; t=${#RIGS[@]}; a=$(( (k-1)*t/n )); b=$(( k*t/n )); RIGS=("${RIGS[@]:$a:$((b-a))}"); echo "  slice $SLICE: rigs $((a+1))-$b of $t"; fi
for r in "${RIGS[@]}"; do
  printf '  %-26s ' "$r"
  out=$(env TICKS="$TICKS" SAMPLE="$TICKS" SWIN="$TICKS" $(extra_env_for "$r") timeout "$(timeout_for "$r")" node "$r" 2>&1)
  rc=$?
  # A rig can exit 0 and still be broken: several report a failed text patch as JSON on stdout.
  err=$(printf '%s' "$out" | grep -oiE '"error":"[^"]*"|^[A-Za-z]*Error: .*' | head -1)
  if [ $rc -eq 0 ] && [ -z "$err" ]; then
    echo "ok"; pass=$((pass+1))
  else
    # A failure that leaves no record cannot be diagnosed. collective-test.js failed once under the
    # full suite and passed 3/3 standalone with the suite's own env, and there was nothing to read:
    # `out` was captured and thrown away. Keep it.
    mkdir -p .smoke-fail
    printf '%s\n' "$out" > ".smoke-fail/$(basename "${r%.js}").log"
    echo "FAIL ${err:-exit $rc} (output: .smoke-fail/$(basename "${r%.js}").log)"; fail=$((fail+1)); failed+=("$r")
  fi
done

echo
echo "  $pass ok, $fail failing"
[ $fail -gt 0 ] && printf '  failing: %s\n' "${failed[*]}"
exit $(( fail > 0 ))
