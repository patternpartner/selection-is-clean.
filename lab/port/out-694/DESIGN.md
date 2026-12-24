# #694: A PROBLEM NO SINGLE CREATURE SOLVES (design; written 10:00 UTC 24 Dec, before any run)
**Why.** #690: at every age a creature is one small pump, `READ, NAND, OUT, NAND, OUT, LOOP`, because any new function pays and one pump makes them all. #691: 4.6x the generations found it an hour sooner, and then both worlds
climbed alike. So what a creature can still learn here is to pump a little better. Nothing a neighbour does changes what is best for it.
**What the record predicts.** #513d: with the strategy heritable, a repeated game started an arms race on 3 of 3 seeds (memory 0.30 to 0.73) and was given up because 8,000 ticks were twenty generations. Short lives make
that about ninety. #512: a choice whose best answer does not depend on the others is a constraint, not a niche. Against it: #424, #456: moving a judge into the world lost; #513d cost 63-94% of the novelty.
**The game: prediction, not cooperation.** In the prisoner's dilemma a good strategy can settle. In matching pennies none can: the MATCHER wins a round if both moves are equal, the MISMATCHER if they differ; a strategy that is a
fixed function of what both have played is beaten by one that remembers enough to predict it. So the best answer always depends on who is about, and beating the present crowd takes more memory than it has.
**A strategy is one of the world's own words**: a table over the inputs (role, then both players' last moves, newest first). At 8 inputs that is three and a half rounds of memory; when a universe opens an input, memory grows.
Inherited from the parent; of births, some flip one row, some NAND the strategy with the parent's last published word (the computing world feeds the playing one), a few take the word itself.
**Pay**: wins go into the recent-income score that decides births (#530), as a share of the mean income, so the game's weight is one number and nothing is minted.
**Model first** (`model.js`, no engine): 1,700 players, births to the best of recent score, random structured words for supply. It must show, with these numbers, that later strategies keep beating earlier ones, before
engine work: time-shift matches among the crowd's samples. If the model settles or cycles on one spot, the design is wrong and it costs nothing.
**What would count in the world**: sampled crowds of strategies at successive hours, played against each other: LATER BEATS EARLIER at every step and against ALL earlier samples (progress), not only the last (a circle); inputs used rising.
**Would remove**: TASK_GAME and its six knobs (#513), whichever way this goes.
