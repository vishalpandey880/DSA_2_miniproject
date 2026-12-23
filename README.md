# PulsePoll — Live Survey Statistics Engine (Simple 4-Part Code)

**Group Case Study No. 2** | **Modules Covered:** I, III, IV

| Field | Details |
| :--- | :--- |
| **Student Name** | **Vishal Pandey** |
| **Roll Number** | **150096725178** |
| **Complete PDF Report** | [**`Live_Survey_Statistics_Engine_Report.pdf`**](Live_Survey_Statistics_Engine_Report.pdf) *(single PDF — includes ALL 7 screenshots + teacher explanation guide!)* |
| **Language** | C++17 (simple, teacher-friendly code split into 4 parts) |
| **Team Split** | 4 separate header files (one per member) + `src/main.cpp` integration |

---

## Single Complete PDF Report

Submit or print this **one single PDF**:
- **[`Live_Survey_Statistics_Engine_Report.pdf`](Live_Survey_Statistics_Engine_Report.pdf)** (14 pages, A4)
  - Cover page with **Vishal Pandey (Roll No: 150096725178)**
  - Problem statement & 4-member code structure diagram
  - Complexity analysis table (vs. brute-force) & real-world justification report
  - **How to Explain This Code in Front of Your Teacher** — opening pitch, exact key lines, dry-run traces on `5, 3, 8, 3, 9, 6, 3`, 5-minute timed presentation script, and top 8 viva Q&As
  - Test runs & **ALL 7 mandatory screenshots** embedded at high resolution
  - Team sheet & pre-submission verification checklist

---

## Problem Statement

**PulsePoll** runs live polls in lecture halls (for example, *"How many hours did you sleep last night?"*). Hundreds of numeric answers arrive one by one. After each response, we want to show:
1. The **median** (middle value)
2. The **most common answer** (mode)
3. **Rank info** (`how many <= x` and `k-th smallest`)
4. **Range count** (`how many answered from a to b`)

Re-sorting the whole list after every answer is too slow ($O(n^2 \log n)$). So we split the solution into **4 simple, custom-built data structures** — one file per team member!

---

## 4-Member Code Split

| Team Member | File | Data Structure | What It Does |
| :--- | :--- | :--- | :--- |
| **Member 1 (Part A)** | [`src/partA_median.h`](src/partA_median.h) | Two Heaps (`MaxHeap` + `MinHeap`) | Finds the running median — Insert $O(\log n)$, Query $O(1)$ |
| **Member 2 (Part B)** | [`src/partB_mode.h`](src/partB_mode.h) | Hash Table (101 buckets, chaining) | Finds the most common answer — Update $O(1)$ avg, Query $O(1)$ |
| **Member 3 (Part C)** | [`src/partC_rank.h`](src/partC_rank.h) | Augmented BST (`leftSize`) | Answers `count <= x` and `k-th smallest` in $O(h)$ |
| **Member 4 (Part D)** | [`src/partD_range.h`](src/partD_range.h) | `count[0..10]` + Prefix Sums | Answers range `[a, b]` in $O(1)$ |
| **Whole Team** | [`src/main.cpp`](src/main.cpp) | Menu-Driven Program (Options 0–9) | Joins all 4 parts on the exact same survey data |

> All core logic (heap `siftUp`/`siftDown`, hash table chaining, BST `leftSize`, and prefix sums) is written manually. No `priority_queue`, `unordered_map`, `map`, `set`, or `std::sort` is used.

---

## Official Sample Input & Output

**Input:**
```text
Responses in order: 5, 3, 8, 3, 9, 6, 3
```

**Actual Output:**
```text
Median after each response: 5, 4, 5, 4, 5, 5.5, 5
Most common answer: 3 (given 3 times)
Responses that are <= 6: 5
3rd smallest = 3; 5th smallest = 6
Responses between 5 and 8 (inclusive): 3
```

---

## All Mandatory Screenshots (Also Embedded in the PDF)

| # | File | What It Shows |
| :---: | :--- | :--- |
| 1 | [`screenshots/01_sample_run.png`](screenshots/01_sample_run.png) | Official sample case (`5, 3, 8, 3, 9, 6, 3`) + Part D Value/Count/Prefix table |
| 2 | [`screenshots/02_partA_edge_cases.png`](screenshots/02_partA_edge_cases.png) | Part A edge cases: empty, single element, `INT_MAX` overflow safety & negatives |
| 3 | [`screenshots/03_partB_edge_cases.png`](screenshots/03_partB_edge_cases.png) | Part B edge cases: empty, tie handling, strict-beat update & negative keys |
| 4 | [`screenshots/04_partC_edge_cases.png`](screenshots/04_partC_edge_cases.png) | Part C edge cases: empty, invalid `k`, duplicates going right & extreme `x` |
| 5 | [`screenshots/05_partD_edge_cases.png`](screenshots/05_partD_edge_cases.png) | Part D edge cases: empty, invalid `a > b`, out-of-range inputs & clipped ranges |
| 6 | [`screenshots/06_test_suite.png`](screenshots/06_test_suite.png) | Automated test suite (`make sanitize` — ASan + UBSan: ALL TESTS PASSED) |
| 7 | [`screenshots/07_system_architecture.png`](screenshots/07_system_architecture.png) | Simple 4-member code structure diagram |

### Architecture Diagram
![Simple 4-Member Code Structure](screenshots/07_system_architecture.png)

### Screenshot 1 — Official Sample Run
![Official Sample Run](screenshots/01_sample_run.png)

### Screenshot 2 — Part A Edge Cases (Running Median)
![Part A Edge Cases](screenshots/02_partA_edge_cases.png)

### Screenshot 3 — Part B Edge Cases (Most Common Answer)
![Part B Edge Cases](screenshots/03_partB_edge_cases.png)

### Screenshot 4 — Part C Edge Cases (Rank Finder BST)
![Part C Edge Cases](screenshots/04_partC_edge_cases.png)

### Screenshot 5 — Part D Edge Cases (Range Report Prefix Sums)
![Part D Edge Cases](screenshots/05_partD_edge_cases.png)

### Screenshot 6 — Automated Test Suite (ASan + UBSan)
![Automated Test Suite](screenshots/06_test_suite.png)

---

## How to Compile & Run

```bash
# Compile and run the menu-driven program
make all
make run

# Run the simple automated test suite
make test

# Run with AddressSanitizer + UndefinedBehaviorSanitizer
make sanitize

# Rebuild the single PDF report
python3 scripts/build_pdf_report.py
```

Or compile directly without `make`:
```bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic src/main.cpp -o build/live_survey
./build/live_survey
```

---

## Project Structure

```text
DSA_mini/
├── README.md                                 # Guide + links to PDF & all 7 screenshots
├── Makefile                                  # Build, run & test commands
├── Live_Survey_Statistics_Engine_Report.pdf  # Single complete PDF report (14 pages)
├── src/
│   ├── partA_median.h                        # Member 1: Running Median (Two Heaps)
│   ├── partB_mode.h                          # Member 2: Most Common Answer (Hash Table)
│   ├── partC_rank.h                          # Member 3: Rank Finder (BST + leftSize)
│   ├── partD_range.h                         # Member 4: Range Report (Prefix Sums)
│   └── main.cpp                              # Integration: Simple Menu Program (0–9)
├── tests/
│   └── test_simple.cpp                       # Checks sample + 2 edge cases per part
├── docs/
│   ├── complexity_analysis.md                # Time & space vs brute-force
│   ├── justification_report.md               # Why each DS was chosen (PulsePoll)
│   ├── test_runs.md                          # Sample + 8 edge cases + screenshots
│   └── team_sheet_and_demo.md                # 4-member sheet & 5-minute demo script
├── scripts/
│   ├── capture_screenshots.py                # Captures verbatim CLI output as PNGs
│   ├── generate_charts.py                    # Generates 4-member architecture diagram
│   └── build_pdf_report.py                   # Generates the single PDF via Chrome
└── screenshots/
    ├── 01_sample_run.png
    ├── 02_partA_edge_cases.png
    ├── 03_partB_edge_cases.png
    ├── 04_partC_edge_cases.png
    ├── 05_partD_edge_cases.png
    ├── 06_test_suite.png
    └── 07_system_architecture.png
```

---

## Deliverables

- **Single Complete PDF Report (includes teacher guide & all 7 screenshots):** [`Live_Survey_Statistics_Engine_Report.pdf`](Live_Survey_Statistics_Engine_Report.pdf)
- **Complexity Analysis:** [`docs/complexity_analysis.md`](docs/complexity_analysis.md)
- **Justification Report:** [`docs/justification_report.md`](docs/justification_report.md)
- **Test Runs & Screenshots:** [`docs/test_runs.md`](docs/test_runs.md)
- **Team Sheet & 5-Minute Demo Script:** [`docs/team_sheet_and_demo.md`](docs/team_sheet_and_demo.md)

---

## Author

- **Name:** Vishal Pandey
- **Roll Number:** 150096725178
- **Case Study:** Group Case Study No. 2 — Live Survey Statistics Engine (PulsePoll)
