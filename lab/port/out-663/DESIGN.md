# #663 design: the paid grade's ceiling above 255, now that noise is refused (a null that may have expired)
#627: TASK_ZMAX 1023 drove what is new to 0.78-0.81 of a random table's grade with no more found: paying for formula size past 255 paid
for incompressibility. #584 since refuses pay for any function graded at half of noise or more, wherever a world opens. So a higher ceiling
can now pay only for structured depth (255 up to half of noise: 951 at 11 inputs, 1,904 at 12). Question: does that find more DEEP
STRUCTURED functions (zQ, under a quarter of noise) without losing count, or does it drive what is new up to the refusal line?
Design (node, 3 seeds, 6,000 ticks, fresh default TASKS worlds): base 255 against 4095. Read zQ, zLo, count, the uncapped mean grade of
what is new (zSum/zN, against ZNOISE for the inputs held), inputs held, and wall time.
- zQ per CPU-second ahead by > 1.3x on 2 of 3 seeds, count not below 0.9: a field design pair.
- Otherwise: record (the grade's ceiling stays a guard).
