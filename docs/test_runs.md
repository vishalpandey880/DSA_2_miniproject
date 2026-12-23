# Test Runs & Mandatory Screenshots

**Student:** Vishal Pandey | **Roll Number:** 150096725178
**Case Study:** Group Case Study No. 2 (PulsePoll — Simple 4-Part Code)

All screenshots below show the **actual output** of the simple 4-part C++17 program (`./build/live_survey` and `./build/test_simple_san`).

---

## 1. Official Sample Case

**Input:** `5, 3, 8, 3, 9, 6, 3`

| Output Check | Expected | Actual | Status |
| :--- | :--- | :--- | :---: |
| Median after each response | `5, 4, 5, 4, 5, 5.5, 5` | `5, 4, 5, 4, 5, 5.5, 5` | PASS |
| Most common answer | `3 (given 3 times)` | `3 (given 3 times)` | PASS |
| Responses `<= 6` | `5` | `5` | PASS |
| 3rd & 5th smallest | `3rd smallest = 3; 5th smallest = 6` | `3rd smallest = 3; 5th smallest = 6` | PASS |
| Responses between `5` and `8` | `3` | `3` | PASS |

![Official Sample Run](../screenshots/01_sample_run.png)

---

## 2. Part A Edge Cases (`src/partA_median.h`)

1. **Empty & single element:** Empty prints *"No responses yet."* Single element `7` gives median `7`.
2. **`INT_MAX` overflow safety & negatives:** `2147483647, 2147483647` gives `2147483647` (no overflow). `-10, -2, 4, 10, -5` gives running medians `-10, -6, -2, 1, -2`.

![Part A Edge Cases](../screenshots/02_partA_edge_cases.png)

---

## 3. Part B Edge Cases (`src/partB_mode.h`)

1. **Empty & ties:** Empty prints *"No responses yet."* Unique input `4, 7, 2` keeps first answer reaching max (`4`, `1 time`); adding `7` updates mode to `7 (given 2 times)`.
2. **Negative keys:** `-3, -3, -3, 5, 5` hashes negatives safely and returns `-3 (given 3 times)`.

![Part B Edge Cases](../screenshots/03_partB_edge_cases.png)

---

## 4. Part C Edge Cases (`src/partC_rank.h`)

1. **Empty & invalid `k`:** Empty queries handled safely. On `5, 5, 5, 2`, `k = 0` and `k = 5` print out-of-range errors.
2. **Duplicates & extreme `x`:** `1st smallest = 2`, `4th smallest = 5`; `x = 1` returns `0`, `x = 5` returns `4`, `x = 100` returns `4`.

![Part C Edge Cases](../screenshots/04_partC_edge_cases.png)

---

## 5. Part D Edge Cases (`src/partD_range.h`)

1. **Empty & invalid range `a > b`:** Empty `[0, 10]` returns `0`; `[8, 3]` prints *"Invalid range: a must be <= b."*
2. **Out-of-range values & boundaries:** `-5` and `15` are safely skipped in Part D with a note. `[0, 0] → 2`, `[10, 10] → 1`, `[-3, 5] → 2`, `[11, 20] → 0`.

![Part D Edge Cases](../screenshots/05_partD_edge_cases.png)

---

## 6. Automated Test Suite (`tests/test_simple.cpp` with ASan + UBSan)

Compiled and run via `make sanitize` (`-fsanitize=address,undefined`): zero errors, zero warnings, zero memory leaks.

![Automated Test Suite](../screenshots/06_test_suite.png)
