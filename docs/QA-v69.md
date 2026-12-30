# v69 — sixth full PPSSPP round, 2026-12-30 16:16 MSK
- Exact EBOOT SHA-256: 6ee9b51f3ff93e0863c5aebbe95de03e299389246c53089ba2fb3b72b63f2fd7. DATA.PSP 67fcb85e1dcac321f9dc7530fe42651cf4d07ba560f2c1f92a4fde0f1852e436.
- All 17 episodes passed via actual isolated controller input (read-only state/debugger; no emulated RAM writes), score at or above quota, host return 0; 17/17 score, tricks and terminal frame match v68. No asset/cache failure logs.
- Screen comparison 548 corresponding game captures, 538 identical to v68. Six expected tutorial text changes strictly within the first line, four Sofa progress digit/bar differences caused by actual input sampling on frame 716 instead of 715; both actions last exactly 115 frames, end frames 831/830, identical subsequent state at macro f967, all door logs and terminal score/frame identical. Not a gameplay regression. No other pixel differences.
- T2/T3 actual screenshots confirm text readable: “Вуди сам положит вещи в инвентарь. Повторно нажимать X не нужно.” Bathroom fixed frame f2349 file is byte-identical to v68, SHA d1e1093788dbaa84607a8c6ad4d28209f192095c1ef622f61a30c2b6eb300538, slip no longer draws over solid bathroom wall.
- Prior v67 expanded host random test 2,720,000 steps / 640 simulated restarts with ASan/UBSan no diagnostics; 112 floor, 420 door X/up, 82/82 container payload tests. Runtime code unchanged in v68/v69. Separate actual v67 Pie foam target and pig cookie chain verified. Fourth and fifth all 17 episodes passed too.
- No confirmed new defects in sixth tested routes. Not exhaustive every alternate route, original compiled HAL parity or physical console performance. At the time of the test, v69 was a local candidate; no physical gameplay or installation was part of this run. The exact previous v67 source checkpoint remains available.

| Episode | Score/quota | Tricks | Terminal frame |
|---|---:|---:|---:|
| level_DIY | 73/70 | 6 | 16600 |
| level_art | 66/60 | 5 | 6007 |
| level_barbecue | 79/75 | 5 | 8329 |
| level_bath | 81/75 | 8 | 10154 |
| level_fitness | 72/65 | 8 | 13428 |
| level_hunter | 75/75 | 8 | 19812 |
| level_laundry | 71/60 | 6 | 10682 |
| level_mail | 61/60 | 3 | 4365 |
| level_peep | 100/50 | 4 | 5362 |
| level_piano | 73/70 | 7 | 10601 |
| level_pie | 68/65 | 5 | 6667 |
| level_pig | 71/70 | 5 | 9007 |
| level_sofa | 100/55 | 6 | 9383 |
| level_suntan | 79/65 | 5 | 13318 |
| tutorial_1 | 100/100 | 1 | 794 |
| tutorial_2 | 97/97 | 2 | 2466 |
| tutorial_3 | 100/100 | 1 | 2869 |
