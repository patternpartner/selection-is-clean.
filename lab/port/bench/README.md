# The phone world on a page (#700)
`bench.c`: creatures are programs of the engine's six task ops on four words of 2^8 bits, judged by the engine's own grade (SZ4 table, Shannon split, ZTENT) and pools; the best recent earners fill the places of the dead. Left out: amplitude,
the cosmos, encounters, every other opcode (blanks here), the germline. `gcc -O3 -march=native -o bench bench.c -lm; ./bench SEED=1 TICKS=12000` from this folder: a life is 16 ticks (the engine: about 400), so 1,600 ticks are a night's hundred
generations, in about half a minute.
**Checked against the engine** (four seeds, 12,000 ticks): a random word grades 235 (234); average pay 42-45 of 58 (37-48); paid words a step 0.43-0.48 when mature (0.37-0.45); the same pump evolves (READ, NAND, OUTPUT, NAND, OUTPUT, LOOP
plus padding that lengthens the run); most early gain is length. **Not the same**: the first hundred generations are slower here.
**What it says beyond the engine's horizon**: at equal steps each tenth over the one before reads 0.94-1.05 from about tick 7,000-9,000 (450-550 generations). Adaptation ends.
Use it to refuse ideas cheaply. A result here is a reason to try the engine, never a result about it.

## asks.c (#701): a world that asks
`gcc -O3 -march=native -o bench-asks asks.c -lm; ./bench-asks SEED=1`. Creatures cannot hear each other. Each inherits a circuit (IN, NAND, COPY, OUT on R words) run on the bare inputs. The world keeps a list of M wanted functions;
when a share MAST of the living do one it is mastered, and new wants are NANDs of two mastered ones (level = 1 + the higher part).
- `MODE=0` that; `MODE=1` nobody is paid (drift); `MODE=2` wants of matched depth built from the bare inputs (no stepping stones).
- Pay: `B=0`: each want is a pool shared by all who do it (`TH` softens the crowding). `B>0`: income is exp(B x the levels done), so skills add up.
- `TRUNC=.1` births to the best tenth by income, as the engine's ranking; `SDN` noise on that ranking; `FOUND=1` starts from a two-input NAND.

What design showed (seeds 1, 11, 12): with SHARED pools creatures hold about five skills for ever and swap one for another (a rare skill always pays best, so nobody gains by collecting). With pay that ADDS UP they collect:
5 -> 149 held, working length 353, still rising at 10,000 generations. From a founder that computes and on the engine's budget (1,700 creatures, best tenth, noise .15-.4) about 100 generations, a night, reach 14-31 held at B=.03, against
0.6-0.8 when nobody is paid. `sweep.sh` runs lines of arguments, four at a time.
