# #774: SLOW WORDS BESIDE FAST ONES. Written 31 Dec 2026, 05:39 UTC, before any field of it has run.
**What.** A circuit works in 16 words, each overwritten about every 16 writes, so nothing it made long ago is at hand (#773: the oldest step that matters to a skill lies about 4,000 instructions back at 3 hours and at 14).
B has ten more words, the first written half as often as a fast one, each next half as often again, so the slowest live about 16,000 writes. Reads are even over all 26. xA.html is main's engine (sha1 8ec78409a488); xB.html is `wide.py` of it with TASK_ASKREG 32, TASK_ASKRN 26, TASK_ASKSLOW 1 as defaults. At 16 words the patched engine's saves are byte-identical to main's.
**Why this shape.** Two universes of circuits alone (README.md): new kinds not splices 2.06x and 1.74x, their summed grade 3.4x and 2.5x, skills held gained 2.6x and 2.75x, for 1.3-1.8x the circuit time. Two other shapes tried on one universe did less (32 even words, 16+16 slow). Already seen there, and so expected: new kinds that need twelve inputs or fewer fall to 0.10x and 0.17x; one universe had 4 large kinds of organism against 8.
**Fields.** Two pairs, both arms of a pair side by side (two cores each, swapped every leg) from ONE saved field, `#long`, three legs of 21 minutes. F34 starts from #767's field after its leg 10 (3 1/2 hours old), F35 from F32's B after leg 3 (young). Read once, after leg 3 of each. F35 is run whatever F34 says, unless F34 fails line 5 or 6.
**Read** with ask-kinds.js on the start and leg 3, each arm by its own engine.
| line | what | needed |
|---|---|---|
| 1 | new kinds not splices (`strict`) gained, B over A | 1.30 pooled over six universes, above 1 in five |
| 2 | mean grade, as a share of noise, of new kinds gained | 1.30 pooled |
| 3 | ticks | 0.85 pooled |
| 4 | kinds of organism of a fortieth or more | 3 or more in five of B's six universes, and 0.70 of A's pooled |
| 5 | page peak in leg 3, B less A | under 600 MB, mean of the pairs; no page above 5,000 MB |
| 6 | no universe under 1,000 at a leg's end, every reload whole, nothing thrown | all |
| 7 | skills of the start's own list a creature still does | 0.90 pooled |
| 8 | a gzipped save | 1.5x at most, pooled |
| 9 | steps that matter to a new skill (needs.js, M=16, largest kind; medians) | 2.0 pooled, above 1 in five: the thing it was built for |

**All hold: B ships** (`TASK_ASKREG=16` restores). **Any fails: it does not on these fields**, and what failed is the next question. Told beside, not ruled on: summed grade, skills held, new kinds of twelve inputs or fewer, skills made in common, circuits' share of a tick.
**What it would not show.** Even if line 9 holds, that late skills need some old step is partly by construction: half of what is read is slow. It would show that evolution builds something harder and more varied with that at hand, not that it accumulates without limit: the slowest word is a window too, a longer one.

## Amended 31 Dec 2026, 05:49 UTC, during leg 1 of F34, before any reading
**Line 10, both arms on ONE list.** More words at hand are more pairs to put together, so `strict` might rise for that alone, and each arm's own list grows toward what it does. So both arms are scored against the asks of BOTH arms' lists at leg 3 together (`ask-kinds.js` ULIST, as #747): skills held on the union, B over A, 1.20 pooled and above 1 in five of six; kinds asked for on the union and made in common (`uKinds`), 1.00 pooled. In circuits alone the own-list `sKinds` were level (1.08, 0.92), so this line can fail.
**Line 9** is read with KN=1, M=16, at most 25 minutes a save; a save not finished by then is reported as not read, and the line is ruled on the universes where both arms were read (at least four, else it is "not read" and B does not ship on it).

## Second amendment, 31 Dec 2026, 05:51 UTC, during leg 1 of F34, before any reading (the measuring session's attack on the ruler)
**1b. A guard against mere combination**: kinds asked for AND made in common (`sKinds`, which more pairs at hand do not raise: 1.08 and 0.92 in design), gained, B over A, 0.95 pooled. If line 1 holds and this fails, the gain is combination and B does not ship.
**2 becomes counts, because a mean rises when the low end thins** (#485): new kinds not splices gained under a quarter of noise (2a) and under an eighth (2b), B over A, each 1.00 pooled. The mean of line 2 is told, not ruled on. Told beside: the share between an eighth and a quarter, the band that mixing would fill.
**9 is partly true by construction, so it does not carry the claim.** It stays as a line for shipping. What would show that late skills come to rest on EARLY WORK is `old.js` (theirs): of the deep steps behind skills new since the start, the share somebody already computed at the start; 2.7% and 4.3% in G. B over A 1.5 or more, pooled over the universes read: "rests on older work" may be written. Less: line 9 is only a longer read path, and is to be called that.
**Kinds and grades are computed by one engine (xB) on both arms' saves**, checked once against xA on an A save.
Not taken: their per-universe form of line 4 (0.70 of A's in five of six). With 4 to 8 large kinds in a universe one kind more or less is 0.7-0.8, and "3 or more in five of six" already refuses an impoverished universe; the six ratios are printed.

---
# Second registration: the same thing on a build that does not waste memory. 31 Dec 2026, 08:33 UTC, before either field has run
**F34 failed line 5** (page peak in leg 3: B 6,772 MB, A 3,988). B is not shipped on it, F35 as first registered is not run, and F34 counts toward nothing below. The cause was not the 26 words but registers written down and never read (#775, now in main; a slow-word universe holds 250 MB on average where it held 506).
**Seen of F34 when this was written** (four universes of six; its largest two were still being read), gained, B over A: strict 2.72 and 1.49; asked for and made in common 1.94 and 0.82; under an eighth of noise 1.61 and 0.75; held on both lists 1.02 and 1.26; ticks 0.925. So lines 1b, 2b and 10a can each fail.
**Arms.** A: xD.html = main's engine.html (sha1 8e0e2aa4b0ea). B: xC.html = the same with 26 words (`wide.py` and `thin.py`; TASK_ASKREG 32, TASK_ASKRN 26, TASK_ASKSLOW 1).
**Fields.** F36 from F31's B and F37 from F32's B, both saved after their leg 3 on 30 Dec, neither ever run or simulated with slow words. Three legs of 21 minutes, both arms side by side, cores swapped each leg. One reading, after leg 3 of each.
**Lines: every one of the first registration as amended, with the same thresholds**, over these six universes. Line 5 also speaks alone after F36's leg 3: if B's peak is over 5,000 MB or 600 above A's, F37 is not run.
**They are run only if F34's last two universes leave its pooled line 1 at 1.30 or more and 1b at 0.95 or more.** Otherwise the idea stops here.
**Decision.** All lines hold: 26 words ship in the phone world. Any fails: not shipped, and slow words are closed in this form; no third registration of the same build.
