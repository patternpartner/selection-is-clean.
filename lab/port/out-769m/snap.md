# What one universe holds, old engine against the forgetting one (out-766/snap.js, node, 30 ticks then a forced GC; measuring session, 31 Dec ~02:30 UTC)
A = G's L40-u0 save on x768 (6ca7fa52fad0); B = M2's leg-3 u0 save (the copy of G's leg 47 after three legs) on xB (e06b915d4b9b). One universe each.
| | buffers MB | heap MB | snapshot MB |
|---|---|---|---|
| A (x768, G L40) | 1,292 | 253 | 1,570 |
| B (xB, M2 leg 3) | 411 | 160 | 597 |
- The difference is circuit blocks: `aProg[].b.c[]` 114.9 + 112.3 MB in A, 1.5 MB in B; `askAt[].V` 33.6 -> 8.4, `askAll` 25.5 -> gone.
- What B still holds, largest first: `aRr[].w` 45 (registers), `aReg` 26, `askKy` 23, `pGenome[].properties` 22, `askKnown[].a` and `.b` 21 + 21
  (#769's two generations of left-the-list keys: 42 MB that A does not have), `oLogK` 17, `tSet5Old` 17, `askBorn`/`askMast`/`askCb` 12 each.
- So forgetting cuts a universe's LIVE set to about 0.37x, while the page's floor fell to 0.72x and its peak to 0.67x (PREREG.md).
  Three universes live at ~0.6 GB each is ~1.8 GB of a 3.15 GB floor: most of the page's floor is not the universes' live set
  (#840: the phone page is live set plus uncollected typed arrays; #841: 5-6 GB of typed-array garbage a minute). A bounded live set
  does not bound the page by the same factor. Caveat: A is leg 40, not 47 (L47 saves were not kept for u0); node, not the page.
