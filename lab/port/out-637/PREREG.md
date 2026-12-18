# #637 — IS NOVELTY AT THE CEILING STILL SELECTED? The shuffle control on a mature field (registered before the first run)
Every shuffle control so far (#376, #397, #457c, #466, #484) ran on FRESH fields, where programs are still evolving. In a mature field most
outputs are paid and 70-85% of payments are new functions (#576), so novelty there may be the evolved programs generating, not selection.
- **Arms.** A = main as shipped. B = the same with `TASK_SHUFFLE=1` in every universe (`#arms=TASK_SHUFFLE:1`): every payment goes to a
  random living creature instead of its computer (same pools, totals and draws per payment).
- **State.** Copies of #601's saved mature field (`/home/user/sw601/prof`, 27 universes at 12 inputs), UNION=bits, PORT 8962, 1,200 s,
  alone, one host, A then B.
- **Measure.** S over the last 10 minutes (sum over universes of n at t=1,200 minus n at t=600), so B has had 10 minutes to lose what
  selection maintained.
- **Reading (it changes the claim, not the engine).** B/A >= 0.80: at this horizon novelty at the ceiling is NOT selection-driven; the
  page must say so, and the next design targets selection at the ceiling. B/A <= 0.50: selection still drives it at the ceiling. Between:
  one pair cannot say; a second pair and a longer horizon.

## Result
A (shipped): S over the last 10 minutes 117,681,507 on 11,159 ticks; per-minute gain rising 5 -> 14 million over the run. B (shuffled, on in
27 of 27): 29,483,051 on 24,465 ticks, flat at 3-4 million a minute. **B/A 0.251 (0.114 per tick): selection still drives novelty at the
ceiling.** One pair, but four times outside the field's pair noise (about 1.2x).
