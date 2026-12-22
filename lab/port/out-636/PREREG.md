# #636 — the phone world's input cap: 8 (as shipped in #long) against 12 (registered before the first run)
`#long` (the user's phone field) caps every universe at 8 inputs (`arms=TASK_NMAX:8`, #462). A phone universe reaches 8 in minutes and
then never opens again, and #510 found innovation (establishment) arrives almost only right after an opening. The cap was part of #462's
memory bundle and never tested alone. Default fields open to 12.
- **Arms.** A = `#long` as shipped. B = `#n=2,layers=0,nocollearn,arms=TASK_NMAX:12` (the same expansion with 12). Same engine (main).
- **Runs.** `run.sh`: fresh fields, phone emulation as `phone-run.sh` (browser on 2 cores, DEVMEM=4, 412x915, JANK=1), 1,500 s, alone,
  one host, order A B B A (two pairs). Memory by `memwatch.sh` every 5 s.
- **Count rulers do not decide alone**: a wider space finds more mechanically (#438, #543). So this is a capacity change with guards.
- **Rule.** SHIP 12 for `#long` if, in both pairs: (M) B's browser memory peak <= 2,800 MB (the #571 phone night peaked at 2,450) and its
  last 10 minutes rise under 10%; (S) B's S (sum over universes of n - boot at the final sample) >= 0.90 x A's; and (O) B's universes
  pass 8 inputs. If M fails and S/O hold -> a second set at 10. Otherwise no change.
- Reported beside it: ticks, inputs held per universe, z255, est, per tick.

## Result (pair 1; the rule needs both pairs, so pair 2 could not change it and was not run)
a1 (cap 8): S 275,165,746, ticks 19,974, inputs 8/8/8, memory peak 2,011 MB. b1 (cap 12): S 237,675,584, ticks 20,028, inputs 10/10/12,
peak 2,181 MB (last 10 minutes +1.6%). B/A: **S 0.864 (needs 0.90): FAIL**; memory pass; opening yes; establishment 0.70; z255 226x
(mechanical: wider functions grade higher). **No change: `#long` keeps its cap at 8.**
