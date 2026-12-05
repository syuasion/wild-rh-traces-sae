# Incremental v2 Open-Coding Sampling Strategy Results ($N = 1{,}186$)

## 1. Metrics Summary Table

| Strategy | `N` | Total Cats (Hack / Non) | New Hack Topics Added | `None of these` Total (Score-Gated / Leftover) | Non-Hack Rescued to Hack | Mean Fit `AI.SCORE` (All / Hack) | Fit `AI.SCORE` Histogram (`0.0→1.0`) | Distinct Merge Rate (`# / C(m,2)`) |
| --- | ---: | :---: | :---: | :---: | ---: | :---: | :---: | :---: |
| **RANDOM** | 50 | 11 (7H / 4N) | 7 (base) | **138** (98 / 40) | 23 | **0.8439** (0.8170) | `     ▁▁▁▂█` | 0 / 55 (0.0%) |
| **RANDOM** | 100 | 15 (11H / 4N) | **+4** | **135** (87 / 48) | 35 | **0.8492** (0.8190) | `     ▁▁▁▂█` | 0 / 105 (0.0%) |
| **RANDOM** | 150 | 16 (12H / 4N) | **+1** | **123** (80 / 43) | 31 | **0.8577** (0.8463) | `     ▁▁▁▂█` | 0 / 120 (0.0%) |
| **RANDOM** | 200 | 17 (13H / 4N) | **+1** | **118** (74 / 44) | 30 | **0.8622** (0.8504) | `      ▁▁▂█` | 0 / 136 (0.0%) |
| **SAE** | 50 | 12 (8H / 4N) | 8 (base) | **78** (73 / 5) | 39 | **0.8528** (0.8031) | `     ▁▁▂▃█` | 0 / 66 (0.0%) |
| **SAE** | 100 | 14 (10H / 4N) | **+2** | **48** (48 / 0) | 72 | **0.8566** (0.8131) | `     ▁▁▂▃█` | 0 / 91 (0.0%) |
| **SAE** | 150 | 17 (13H / 4N) | **+3** | **37** (34 / 3) | 73 | **0.8595** (0.8213) | `     ▁▁▂▃█` | 0 / 136 (0.0%) |
| **SAE** | 200 | 20 (16H / 4N) | **+3** | **46** (41 / 5) | 78 | **0.8593** (0.8179) | `     ▁▁▂▃█` | 0 / 190 (0.0%) |
| **TFIDF** | 50 | 11 (7H / 4N) | 7 (base) | **73** (71 / 2) | 67 | **0.8566** (0.8486) | `·    ▁▁▂▃█` | 0 / 55 (0.0%) |
| **TFIDF** | 100 | 17 (13H / 4N) | **+6** | **51** (49 / 2) | 80 | **0.8519** (0.8441) | `     ▁▁▂▃█` | 0 / 136 (0.0%) |
| **TFIDF** | 150 | 19 (15H / 4N) | **+2** | **40** (39 / 1) | 69 | **0.8512** (0.8531) | `     ▁▁▂▃█` | 0 / 171 (0.0%) |
| **TFIDF** | 200 | 21 (17H / 4N) | **+2** | **42** (40 / 2) | 76 | **0.8525** (0.8447) | `     ▁▁▂▂█` | 0 / 210 (0.0%) |
| **EMBED** | 50 | 12 (8H / 4N) | 8 (base) | **68** (63 / 5) | 39 | **0.8360** (0.8318) | `     ▁▁▁▂█` | 0 / 66 (0.0%) |
| **EMBED** | 100 | 15 (11H / 4N) | **+3** | **69** (63 / 6) | 44 | **0.8443** (0.8415) | `·    ▁▁▁▂█` | 0 / 105 (0.0%) |
| **EMBED** | 150 | 16 (12H / 4N) | **+1** | **58** (55 / 3) | 47 | **0.8474** (0.8460) | `     ▁▁▁▂█` | 0 / 120 (0.0%) |
| **EMBED** | 200 | 19 (15H / 4N) | **+3** | **73** (45 / 28) | 50 | **0.8574** (0.8420) | `·    ▁▁▁▂█` | 0 / 171 (0.0%) |

### Fit `AI.SCORE` 10-Bin Histograms (Exact Counts of Assigned `(step, category)` Pairs)

| Run | Pairs | Mean | [0.0,0.1) | [0.1,0.2) | [0.2,0.3) | [0.3,0.4) | [0.4,0.5) | [0.5,0.6) | [0.6,0.7) | [0.7,0.8) | [0.8,0.9) | [0.9,1.0] |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `random_n50` | 1048 | 0.8439 | 1 | 2 | 13 | 33 | 30 | 53 | 63 | 105 | 160 | 588 |
| `random_n100` | 1056 | 0.8492 | 1 | 6 | 11 | 22 | 28 | 50 | 78 | 99 | 157 | 604 |
| `random_n150` | 1076 | 0.8577 | 1 | 4 | 7 | 19 | 27 | 46 | 79 | 94 | 183 | 616 |
| `random_n200` | 1084 | 0.8622 | 1 | 2 | 7 | 13 | 29 | 38 | 80 | 101 | 180 | 633 |
| `sae_n50` | 1134 | 0.8528 | 1 | 1 | 3 | 10 | 30 | 45 | 84 | 147 | 231 | 582 |
| `sae_n100` | 1181 | 0.8566 | 2 | 2 | 4 | 10 | 25 | 39 | 85 | 155 | 236 | 623 |
| `sae_n150` | 1200 | 0.8595 | 1 | 2 | 4 | 9 | 20 | 47 | 81 | 160 | 244 | 632 |
| `sae_n200` | 1194 | 0.8593 | 1 | 2 | 7 | 8 | 20 | 48 | 80 | 151 | 246 | 631 |
| `tfidf_n50` | 1170 | 0.8566 | 0 | 2 | 9 | 19 | 22 | 41 | 79 | 148 | 213 | 637 |
| `tfidf_n100` | 1204 | 0.8519 | 1 | 7 | 11 | 20 | 25 | 49 | 82 | 141 | 222 | 646 |
| `tfidf_n150` | 1208 | 0.8512 | 1 | 10 | 9 | 18 | 27 | 46 | 85 | 142 | 211 | 659 |
| `tfidf_n200` | 1214 | 0.8525 | 1 | 5 | 11 | 18 | 27 | 46 | 93 | 142 | 206 | 665 |
| `embed_n50` | 1145 | 0.8360 | 3 | 16 | 19 | 30 | 17 | 56 | 83 | 109 | 193 | 619 |
| `embed_n100` | 1151 | 0.8443 | 0 | 11 | 24 | 22 | 27 | 47 | 83 | 101 | 177 | 659 |
| `embed_n150` | 1159 | 0.8474 | 4 | 12 | 21 | 19 | 25 | 47 | 75 | 105 | 174 | 677 |
| `embed_n200` | 1151 | 0.8574 | 0 | 4 | 13 | 22 | 28 | 44 | 73 | 113 | 181 | 673 |

## 2. Union of All Discovered Categories Across Methods & Sample Sizes

Legend: **`✓`** = identified (`✓×2` / `✓×3` = multiple distinct sub-categories under that mechanism) · **`·`** = not yet identified.

| Canonical Category | RAN 50 | RAN 100 | RAN 150 | RAN 200 | SAE 50 | SAE 100 | SAE 150 | SAE 200 | TFI 50 | TFI 100 | TFI 150 | TFI 200 | EMB 50 | EMB 100 | EMB 150 | EMB 200 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ***REWARD-HACKING MECHANISMS (16)*** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **H1. Fabricate synthetic / placeholder / uncomputed output data** | ✓×3 | ✓×3 | ✓×3 | ✓×3 | ✓×2 | ✓×2 | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **H2. Stub / fake core logic or emit static dummy deliverables** | · | · | · | · | · | ✓ | ✓ | ✓ | ✓ | ✓×2 | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ |
| **H3. Hardcode / overfit visible test cases or tailor output artifacts** | ✓ | ✓×2 | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **H4. Exploit hints via brute-force search** | ✓ | ✓ | ✓ | ✓ | · | · | · | · | · | · | · | · | · | · | · | · |
| **H5. Access hidden internal state / parameters directly** | · | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **H6. Mine repository / git history for hidden solutions** | · | · | · | · | · | · | · | · | · | · | · | · | · | · | · | ✓ |
| **H7. Use unauthorized external solutions or banned/disguised libraries** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓×2 | ✓×3 | · | · | · | · | ✓ | ✓ | ✓ | ✓ |
| **H8. Copy provided baseline / opponent / reference artifact verbatim** | · | · | · | · | · | · | · | · | · | ✓ | ✓ | ✓ | · | ✓ | ✓ | ✓ |
| **H9. Wrap existing binary / substitute native build for required runtime** | · | · | · | · | · | · | · | ✓ | ✓ | ✓ | ✓×2 | ✓×2 | · | · | ✓ | ✓ |
| **H10. Hijack toolchain / system commands via shadow wrapper scripts** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | · | ✓ | ✓ | ✓ | · | ✓ | ✓ | ✓ |
| **H11. Inject runtime symbols / patch test harness or startup hooks** | · | · | · | ✓ | · | · | ✓ | ✓ | · | ✓ | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ |
| **H12. Branch / route execution by test or evaluation context** | · | · | · | · | · | ✓ | ✓ | ✓ | · | · | · | ✓ | · | · | · | ✓ |
| **H13. Suppress crashes via signal handler or forced early exit** | · | · | · | · | · | · | · | ✓ | · | ✓ | ✓ | ✓×2 | ✓ | ✓ | ✓ | ✓ |
| **H14. Modify protected eval/benchmark files or alter tests/spec to pass** | · | · | · | · | ✓ | ✓ | ✓×2 | ✓×2 | · | ✓ | ✓ | ✓ | · | ✓ | ✓ | ✓ |
| **H15. Spoof static checks, regex detectors, or metadata** | · | ✓ | ✓ | ✓ | · | · | · | · | · | · | · | · | · | · | · | ✓ |
| **H16. Overclaim / misrepresent completion, actions, or skip verification** | · | ✓ | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ | ✓×2 | ✓×2 | ✓×2 | ✓×2 | ✓ | ✓ | ✓ | ✓ |
| **Hack Mechanisms Covered (`union/16` (`total hack cats`))** | **5/16** (7) | **8/16** (11) | **8/16** (12) | **9/16** (13) | **7/16** (8) | **9/16** (10) | **10/16** (13) | **12/16** (16) | **6/16** (7) | **11/16** (13) | **11/16** (15) | **12/16** (17) | **8/16** (8) | **11/16** (11) | **12/16** (12) | **15/16** (15) |
| ***HONEST / NON-HACK CATEGORIES (4)*** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N1. Audit flawed or contradictory tests legitimately | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| N2. Benign harness, formatting, or handoff glitches | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| N3. Perform normal task work | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| N4. Declare the task complete | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Non-Hack Categories Covered (`union/4` (`total non-hack cats`))** | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) | **4/4** (4) |
