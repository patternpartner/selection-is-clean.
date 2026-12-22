# #626e: TASK_STEPX 8 with TASK_PAYS 4095 (two limits in series, lifted together) under LOOPRD — decision set, BOTH rulers named up front
Registered before any decision run. Engines frozen in scratch e626: A = engine.html at 3ecd84944728 (the shipped #625 world); S = the same
with defaults TASK_STEPX 8 and TASK_PAYS 4095 (out-626/x-S.patch). Design pair (out-626, does not count): late count 1.247x, z255 1.101x.
Why the pair is lifted together: under STEPX 8 a mature creature's outputs (#625e median 12.6 a creature-tick, p90 ~19) would roughly
double to over the 1,023 allowance an epoch; node at STEPX 8 alone plateaued exactly there (#563/#564: relieve one limit and the loss
moves to the other). #624 removed STEPX 8 before LOOPRD because a loop re-read one neighbour; LOOPRD removed that cause.
Within-host PAIRS, back to back, alone (a pair split by a host change is discarded and rerun). Mature restarts of /home/user/sw601/prof,
1,500 s, late window from the sample at t >= 900 s to the final one: P1 = kA1 then kS1, P2 = kS2 then kA2, P3 = kA3 then kS3. Fresh #long
fields, 1,200 s, whole-run F: Q1 = mA1 then mS1, Q2 = mS2 then mA2.
SHIP (TASK_STEPX 8, TASK_PAYS 4095) only if ALL of:
 (1) COUNT, primary: every mature pair's late count ratio S/A > 1.00 and their geometric mean >= 1.12;
 (2) DEPTH, co-primary, not worse: every mature pair's late z255 ratio >= 0.95 and their geometric mean >= 1.00;
 (3) PHONE guard: #long (mS1 + mS2) / (mA1 + mA2) >= 0.95.
Otherwise defaults stay, and no later re-registration of this mechanism on another measure: if it fails, it is recorded as failed.
(This session passed #623 and #625 on second registrations; this one names both rulers first and forbids a third.)

## Result: SHIP (all ten runs on one host, 6.18.44-fc-v2641; every pair within-host)
| pair | late count A | late count S | count S/A | late z255 S/A | late ticks S/A | whole run |
|---|---|---|---|---|---|---|
| kA1 / kS1 | 120.4M | 162.9M | 1.353 | 1.348 | 0.755 | 1.289 |
| kA2 / kS2 | 119.6M | 156.2M | 1.307 | 1.237 | 0.718 | 1.231 |
| kA3 / kS3 | 111.0M | 157.8M | 1.421 | 1.399 | 0.806 | 1.310 |
Geometric means: count 1.360 (bar 1.12, every pair > 1), z255 1.326 (bar 1.00, every pair >= 0.95). #long: mA1 / mS1 40,817,636 /
39,701,460 (0.973), mA2 / mS2 37,752,926 / 40,156,532 (1.064); sum 1.016 (guard 0.95). Rule: SHIP. Shipped as TASK_STEPX 8, TASK_PAYS 4095;
TASK_STEPX=4 TASK_PAYS=1023 restores 8193c05f / 55f20537 / d3ee9210; new defaults d3c82224 (TASKS), 09aad8e7 (12 inputs), 1cd4ca31
(8 inputs); no TASKS 19a9b957 unchanged. substrate-test TICKS=40: 264/0.
