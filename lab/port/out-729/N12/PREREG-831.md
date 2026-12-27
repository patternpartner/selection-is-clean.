# #831 (measuring session): #729's HORIZON, N12 carried on, legs 6-12

Registered 27 Dec 2026 06:20 UTC before leg 6. Design and rule are the engine session's (message 06:16 UTC); I run and read.
- Both arms continue from their own N12 profiles at the end of leg 5. From leg 6: A = out-729/y8-A.html (5ef6aec9718b), B = y8-B.html
  (702e457b90b9): the same worlds as x8-A/x8-B (engine session's samecheck on three saves, a simulated leg's save sha1-identical),
  cheaper. Same arrangement (`#long`, SECS 1260, JANK=1, HIST=1, UNION=bits, cores swapped, one leg a job). Every leg's saves kept.
- Read ONCE at leg 12 (ask-read.js, REF = N11's A-L5 saves; ask-cost.js; asksize.js; memory log).
- H1 STAYS if B's sCoreQ at leg 12 is at least 2x A's in 3 of 3 universes AND B's gain in sCoreQ over legs 10-12 is at least half
  its gain over legs 3-5. H1 fails on the ratio: the default goes back. Fails on the gain alone: stays, and what bends it is next.
- NOTE: N12's leg-1 to leg-3 saves were deleted before this registration (as each leg finished, to save disk), so the leg-3 sCoreQ
  does not exist. The early gain is taken as described in the engine session's reply below (recorded before any leg past 5 is read).
- Guards at leg 12: starting lists >= 0.9, near-noise share <= 10%, variety >= 100, cost <= 5% of a tick, renderer <= A + 1 GB,
  ask save <= 1.5 MB gz.
- Reported per leg 5-12: skills, sCoreQ, sOwnQ, mean grade of skills, length, share of skills needing 6+, 7+, 8 inputs.
- EARLY GAIN (engine session's pick, 06:20 UTC, before any leg past 5 was read): (ii). Summed over the three universes, B's
  sCoreQ gain from the common start (N11's A-L5 saves, the same for both arms) to leg 5, divided by 5, times 2, against B's
  sCoreQ gain from leg 10 to leg 12. H1's second clause holds if the second is at least half the first.
