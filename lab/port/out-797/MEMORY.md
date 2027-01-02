# Field B's page memory, a forecast written 11:06 UTC,  1 Jan 2027 at leg 16
Peaks by leg rose 2,474 (leg 8) to 2,842 MB (leg 15). Looked at u1's saves only for what it holds (`out-766/snap.js`, 30 ticks in, INDEX the #799 engine), nothing of the claim's readings.
Leg 4 to leg 12: array buffers 204 MB both, heap 87 to 117 MB. Of the 30 MB, 18 are `askKnown`, the skills mastered once and gone from the list, which are not to be asked for again (the save's `ask.pk`: 0.2, 1.3, 4.3, 7.3 MB at legs 2, 4, 8, 12). It is bounded: two generations of 1,048,576 keys, 38 MB a million, so at most about 60 MB a universe more than at leg 12. The saves' other parts level off.
**Forecast:** leg peaks stay under 3,400 MB to leg 68. Over that in two legs running: something else grows, and it is looked for the same way at the next saved leg.

## Corrected 12:57 UTC, after leg 20 (peak 3,173, floor 2,067)
The cause above is a smaller part than I said: it came from one universe 30 ticks after a load, when a table used only for loading stands beside the rest. Read again on u0, 250 ticks after the load, leg 12 against leg 20: 429 to 500 MB in all. Of what can be told apart (301 to 375): rows of who does what 47 to 70 (`k.up.dc`, `k.up.up`, `k.dc`), the forgotten skills 10 to 21, the list of asks (`askKy` and its neighbours) about 60% longer, registers 25 to 33, each creature's genome 10 (how V8 holds it, no growth).
So what grows is mostly the number of different skills alive in a universe, as its kinds draw apart. An organism's length is held, and kinds were seen to level at 15-20 a universe by leg 8-16 (#778), so it should level too, **but that is an expectation and not a bound in the code**, unlike the forgotten skills. The forecast (under 3,400) stands as written and may fail.

Leg 22 (5,813 ticks) ran beside #903's tests, a page check among them: its ticks are not to be compared. The cause of most of the growth was found there, dead cache entries (OEE #903), and removed on main; this field stays on #797's engine, so its peaks go on as they were.

Ticks a leg, 8,149 at leg 8 and 6,243 at leg 28: one universe (u0) profiled under node at both, 249 and 284 ms a tick. +12 taskOpN, +11 oSzB (the grade), +9 oSlot, +5 taskRebuild5, +3 seen5Add: the creatures' programs make more words a tick and more of them have to be graded and kept. The circuits cost what they did. Nothing to mend.

Leg 32 was cut at about ten minutes by a container restart at 17:05 UTC; it was started again from the stored field (a page that lost its browser, #426), so leg 32 as read begins some ticks after leg 31 ended, and its lifetime ticks count both.
Leg 32's file holds both runs, so its 10,842 ticks in legs.txt count the cut one too; the whole leg ran 7,757 (241,955 to 249,712), all three restored at its start.

## The forecast FAILED at legs 38 and 39 (3,547 and 3,853 MB; written 20:20 UTC, 1 Jan 2027)
Not a spike alone: the median after four minutes went 2,609 (leg 34), 2,584 (37), 2,666 (38), 2,809 (39). Looked for as written, on u1, the largest universe, 250 ticks after a load with this field's own engine, leg 28 against leg 36: 539 to 575 MB. What grew: the skills not to be asked for again (`askKnown`, both generations now standing at their full 21 MB), the pool the asks are drawn from (WebAssembly memory 25 to 34 MB; its limit is 75),
the second generation of functions found (8 to 17, its limit). Circuits, their blocks and the rows of who does what did not. All of these have an end in the code, and two of the three are there. It is about 36 MB a universe, so it explains a hundred of the page's two hundred; the rest I take for garbage waiting longer behind a larger heap (#753), not shown. #903's 68 MB a universe are also in this engine and gone from main's.
**What follows:** nothing is changed in the field. If a median after four minutes passes 3,100 in two legs running, it is looked for again in all three universes.
Legs 69 on: company for #910 only, no part of the claim.

**Legs 69-88: #851** (the measuring session's registration, `out-850/CLAIM-851.md`, commit 3a7afb42, 11:09 UTC 2 Jan, before any reading of a leg past 68). Known for B from legs 21-40: lowest floor 1,975 MB (so 2,172 allowed), highest peak 3,853 MB (4,816 allowed). Leg 69 was run beside #910's run 4 and is part of it. The line above, "no part of the claim", meant #850.
