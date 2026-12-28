# #738: could a circuit's words be shared decision diagrams instead of whole tables? A bench, nothing built
`bdd.js` runs circuits of two grown saves (16 inputs, 161-189 thousand instructions, two circuits each) both ways in plain JS. Every shown function compared (one in 501) was the same.
A NAND: 11-16 us as diagrams, 2.5-2.8 us as tables; 26-36 new nodes a NAND; a shown function takes 37-45 nodes at the median, 1,027 at most among those sampled.
A table doubles with each input and a diagram need not, so by these numbers the two would cross near 18-19 inputs (a projection: nothing wider was run, and the engine's own tables use SIMD, which moves the crossing further out). Not worth building at sixteen inputs.
Note: run at low priority beside browser rigs, so the times are rough.
