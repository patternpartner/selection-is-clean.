# #791: words on their way (drawing only)
A grown universe ticks once or twice a second and was drawn every fourth tick: one new picture every two or three seconds on two cores, slower on a phone. I meant to smooth the creatures' movement and measured it first: 0.4 of a unit a tick, a tenth of a pixel on a phone. There is nothing to smooth. What moves in this world is what creatures say to each other (#673), and every reader already has a thread to whoever it read.
So a spark runs down each thread from the speaker to the listener, over a kept copy of the last whole picture, while the universe works.
A worker's canvas is only shown when the worker lets go of the thread, so the long pass over the creatures' programs (87% of a tick) now lets go between two creatures every 70 ms. `loop()` is a generator run to its end wherever nothing is drawn.
Nothing else of a universe runs in the middle of its tick: a message to the worker finishes the tick first (`api.finish`), and packets from other universes wait for its end.
- `flow-test.js`: cut after every eighth creature, sometimes finished from outside half way: the same digest as the world never cut.
- `fps.js`, `fps.py`: pictures a second by the browser's own screencast.
- `cost.sh`, `cost.txt`: ticks from one saved field, old, new, new, old.

## Result: shipped
Pictures a second over 30 s, one grown field on two cores (u0, u1, collective): 0.33, 0.54, 0.33 before; 2.5, 6.0, 2.3 after. Ticks over the same six minutes (A B B A): 2,524 before, 2,650 after; the universe that has a worker to itself 711 and 647, so the sparks cost it about a tenth and the two that share one take turns better.
flow-test ok; slot 15/0, mind-persist 10, phone-default 8/0, history 6, popfail, popspare, popstall, hardkill 3 of 3.
`ART_FLOW=0` (`globalThis.__ART_FLOW`) draws as before. Only where creatures carry circuits.
