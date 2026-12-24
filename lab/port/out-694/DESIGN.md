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

## Model results (10:12-10:20 UTC)
- **Tables, neighbours only: circles.** Later against earlier about 0.50 at every distance (two seeds, 300 generations).
- **Tables with an archive of the dead** (nine matches in ten): later beat earlier (0.64-0.69 at 300 generations), and keep doing so for 1,500 if the archive never forgets (0.66-0.77), but not if it does (0.50-0.52).
- **It was memorising.** Against 400 random strangers no trend (0.69 flat, 0.53 flat); against a separately bred line it FELL (0.65 to 0.55). A table of three rounds cannot hold a general skill. The design above is wrong as written.
- **Programs with registers that last through a match** (`model2.js`), 60 generations: no archive, flat on two seeds; half the matches against the archive: flat on one seed, and on the other strangers 0.50 to 0.66,
  a separate line's last 0.49 to 0.84, length 7 to 18. That is the first general skill here, on one seed of two.

## The model question, written 10:21 UTC before its runs
`model2.js`, 400 generations, P 200, seeds 11-16, HOF 0 and 0.5. SKILL of a run = win rate of its last three tenths against the 160 strangers. It CLIMBS if skill is at least 0.58 and the last three tenths beat the
fourth to sixth by 0.02 or more (still climbing late).
- HOF 0.5 climbs on at least 4 of 6: this is the shape to build in the engine (programs playing, the ground remembering), and a design follows.
- It reaches 0.58 but stops climbing: skill has a ceiling in this game too; look at what sets it (REG, CAP) before any engine work.
- 3 or fewer: seed 2 was luck; the game is dropped.
- HOF 0 climbing as often: the archive is not needed, build the simpler one.

## RESULT (10:35 UTC): DROPPED by the rule. One seed of six climbs
Skill (last three tenths against strangers), archive arm, seeds 11-16: 0.575, 0.533, **0.613**, 0.499, 0.531, 0.570; 0.58 needed on four. No archive: 0.551, 0.508, 0.564, 0.523, 0.562, 0.576. Seed 2 was luck.
Programs grew to the cap (48) in both arms, so length says nothing about skill here either. Tables circle or memorise; programs learn once in a while and lose it. Two designs refused for about five minutes of processor time.
**What stays**: test a creature-level game in a model with (1) strangers it was never bred on, (2) a separate line, before building it. "Later beats earlier" was true of the memorisers.
