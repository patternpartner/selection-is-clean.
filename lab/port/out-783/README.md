# #783 (design, a model): bodies steered by evolved functions, where one creature can catch another
`lab/port/bench/chase.c`. The kinds of #752 do not touch each other but for room (#778), and three games between circuits are closed (#694, #739, #779: later beat their parents and get no stronger). What those games lacked is a body: where, when and from which side. So: creatures on a torus, steered by their circuits, take each other from behind or the side.
First look, seed 1, tags that give safety: one tag has the world within a tenth and takes fall from .3 to .01 a tick. A shared tag is a safe-conduct and the commonest wins; ANY=1 takes that away.
## Written 20:55 UTC, 31 Dec, before a run with ANY=1
Seeds 1 2, T=1,000,000 (some 1,000 generations if lives come out short), ten tenths; contests half and half in 4,000 ticks. SHUF=1 (random parents) beside seed 1.
- WORTH GOING ON: on both seeds, against the STRANGERS' middle tenth, tenths 8-10 take at least 1.5 times what tenths 3-5 do (geometric means), and the gates used still rise. Then six unseen seeds, and only then a thought of the engine.
- Else: closed with the other three, and no more games of creature against creature without something new to say why.

## Ruled 21:20 UTC, 31 Dec: CLOSED
Against the strangers' middle tenth, tenths 8-10 over 3-5: 1.06 on seed 1, 1.02 on seed 2 (1.5 needed). The last tenth against its own earlier ones: 0.98-1.20 and 0.87-1.41, nearly all of the gain in the first tenth or two. Lives of 40 to 70 ticks, so 1,000,000 ticks are some 15,000 generations or more; gates that matter stay at 33 to 54 from the second tenth on while the circuits stand at their cap. The random-parents run was not made: nothing rests on it.
Bodies change nothing in this: how to steer behind another is learned at once and there is no more to learn. Fourth game, same end. **What a game asks for is finished when it is won often enough; what #704's world asks for is made out of what is known, and that is why it goes on.**
