# Team Sheet & 5-Minute Demo Script (4-Member Split)

**Case Study:** Group Case Study No. 2 — PulsePoll (Live Survey Statistics Engine)
**Modules Covered:** I, III, IV
**Lead / Author:** **Vishal Pandey** | **Roll Number:** **150096725178**

---

## 1. Team Sheet (One File Per Member)

| Team Member | Assigned Part | Source File | Data Structure | Name / Roll No. |
| :--- | :--- | :--- | :--- | :--- |
| **Member 1** | **Part A** — Running Median | `src/partA_median.h` | Two Heaps (`MaxHeap` + `MinHeap`) | Vishal Pandey (`150096725178`) *(or teammate)* |
| **Member 2** | **Part B** — Most Common Answer | `src/partB_mode.h` | Hash Table (101 buckets, chaining) | *(Member 2 Name / Roll No.)* |
| **Member 3** | **Part C** — Rank Finder | `src/partC_rank.h` | Augmented BST (`leftSize`) | *(Member 3 Name / Roll No.)* |
| **Member 4** | **Part D** — Range Report | `src/partD_range.h` | `count[0..10]` + Prefix Sums | *(Member 4 Name / Roll No.)* |
| **Whole Team** | **Integration** | `src/main.cpp` | Menu-Driven Program (Options 0–9) | All 4 Members (Lead: Vishal Pandey, `150096725178`) |

> *Note:* If submitting individually, **Vishal Pandey (150096725178)** is the sole author of all 4 parts and `src/main.cpp`. For a 4-member group viva, fill in Member 2–4 names above.

![Simple 4-Member Code Structure](../screenshots/07_system_architecture.png)

---

## 2. 5-Minute Demo Script (What Each Member Says)

### 0:00 – 0:45 | Opening (45 sec — Lead / All)
- Introduce **PulsePoll**: live numeric survey answers stream in (`5, 3, 8, 3, 9, 6, 3`).
- Explain why re-sorting every time is too slow ($O(n^2 \log n)$).
- Show the 4 separate header files (`partA_median.h` to `partD_range.h`) joined in `main.cpp`.

### 0:45 – 1:40 | Member 1 — Part A: `partA_median.h` (55 sec)
- *"My file uses two custom binary heaps: `maxHeap` for the smaller half and `minHeap` for the larger half."*
- Explain `siftUp`, `siftDown`, and keeping heap sizes within 1.
- *"Adding takes $O(\log n)$, reading the median takes $O(1)$."*

### 1:40 – 2:30 | Member 2 — Part B: `partB_mode.h` (50 sec)
- *"My file uses a custom hash table of 101 linked-list buckets mapping answer to count."*
- Explain `hashFunc(key)` handling negative numbers and updating `bestAnswer` when `newCount > bestCount`.
- *"Updating takes $O(1)$ average time, reading the mode takes $O(1)$."*

### 2:30 – 3:30 | Member 3 — Part C: `partC_rank.h` (60 sec)
- *"My file uses a BST where each node stores `leftSize` (number of nodes in its left subtree); equal values go right."*
- Show how `countLessOrEqual(x)` adds `leftSize + 1` when going right, and `kthSmallest(k)` checks `k == leftSize + 1`.
- *"Both queries take $O(h)$ without sorting."*

### 3:30 – 4:20 | Member 4 — Part D: `partD_range.h` (50 sec)
- *"My file keeps `count[0..10]` and builds `prefix[0..10]` when a report is asked for."*
- Show `prefix[8] - prefix[4] = 3` for range `[5, 8]`.
- *"Range queries run in $O(1)$, and invalid ranges like `a > b` or values outside `0..10` are handled safely."*

### 4:20 – 5:00 | Live Program Demo & Tests (40 sec — Whole Team)
- Run `./build/live_survey`, press **`3`** (Official Sample Case) and **`8`** (range `[5, 8]` table).
- Confirm exact match: medians `5, 4, 5, 4, 5, 5.5, 5`, mode `3 (3 times)`, `<= 6` is `5`, `3rd = 3`, `5th = 6`, range `[5, 8] = 3`.
- Run `make sanitize` to prove **ALL TESTS PASSED** with zero memory or compiler errors.
