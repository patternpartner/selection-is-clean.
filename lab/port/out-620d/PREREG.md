# #620 decision set: the two-output founder (TASK_FOUT2), registered before the first decision run

Design pair (out-620/, both fields together): B 1.85x distinct functions at 20 minutes, size >= 17 1.42x. Engines frozen in the scratch
dir: A = engine.html at this commit (TASK_FOUT2 default 0), B = the same with default 1 (one token changed).

Runs, each ONE field alone on the machine, 1,200 s, from fresh (no profile), in this order:
default field (bare link): A1 B1 B2 A2 B3 A3 A4 B4; then #long: LA1 LB1 LB2 LA2.

Measures at the final sample (t 1200): F (distinct functions in the field's union); the deep count, the sum of D.ge17 over every sample (exact: D is per sample window; fixed before any decision run finished); universes at seven
inputs or more (OPEN.n). Pairs: (A1,B1) (A2,B2) (A3,B3) (A4,B4).

SHIP (default TASK_FOUT2 1) only if ALL of:
1. default field: every B's F above every A's F, and the median pair ratio >= 1.2;
2. depth guard: median pair ratio of the deep count >= 0.9;
3. opening guard: universes at >= 7 inputs summed over B1-B4 >= 0.8x the same over A1-A4;
4. phone guard (#long): LB1+LB2 F >= 0.95x LA1+LA2 F.
Otherwise the default stays 0 and the knob is removed. Horizon: 20 minutes from a fresh field. The design reading suggests the effect is
the first ~2,500 ticks per universe (#619), so a pass is a claim about fresh fields and reseeds, not about a mature field; say so.
A container restart moving the host mid-set: log `lscpu` model and ticks per run; runs on different hosts are not pooled.
