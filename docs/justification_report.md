# Justification Report — Data Structure Choices for PulsePoll

**Student:** Vishal Pandey | **Roll Number:** 150096725178
**Case Study:** Group Case Study No. 2 (PulsePoll — Live Survey Statistics Engine)

---

## Real-World Context: PulsePoll & Live Polling Apps

Platforms like **Mentimeter**, **Slido**, and **Kahoot** collect hundreds of answers in seconds during live lectures. The screen must show updated statistics immediately after each vote without freezing or wasting CPU re-sorting the entire list.

Each team member chose one data structure best suited to their exact question:

---

## Part A (`partA_median.h`) — Two Heaps vs. Alternatives

| Alternative | Insert | Get Median | Verdict |
| :--- | :--- | :--- | :--- |
| **Two Heaps (Chosen)** | $O(\log n)$ | $O(1)$ | Best choice: fast insert, instant median, simple array logic. |
| Re-sort array every time | $O(n \log n)$ | $O(1)$ | Rejected: $O(n^2 \log n)$ total is too slow for live updates. |
| Keep sorted array | $O(n)$ | $O(1)$ | Rejected: shifting elements on each arrival is $O(n^2)$. |
| Quickselect on each refresh | $O(1)$ | $O(n)$ | Rejected: slow when the median must update after every single vote. |

**Real-world use:** Live poll dashboards and response-time monitors use two heaps so the middle value is always sitting at the heap top.

---

## Part B (`partB_mode.h`) — Hash Table vs. Alternatives

| Alternative | Update Count | Get Mode | Verdict |
| :--- | :--- | :--- | :--- |
| **Hash Table + Best Tracker (Chosen)** | $O(1)$ avg | $O(1)$ | Best choice: works for any integer (even negatives) and tracks top answer instantly. |
| Direct array `count[v]` | $O(1)$ | $O(K)$ | Rejected for general mode: breaks if answers are outside `0..10` (e.g., age or marks). |
| Scan full list every time | $O(1)$ | $O(n^2)$ | Rejected: far too slow as responses grow. |
| Ordered map / BST | $O(\log u)$ | $O(1)$ | Rejected: extra overhead when we don't need keys sorted. |

**Why 101 buckets with separate chaining?**
- Simple, easy to explain in a viva, and uses a prime number to reduce collisions.
- `key % 101` (with `if (h < 0) h += 101`) safely supports negative numbers and `INT_MIN`.
- *Future upgrade:* For millions of distinct values, add automatic rehashing when load factor exceeds `0.75`.

**Real-world use:** Live vote counters, trending hashtags, and YouTube Live poll tallies.

---

## Part C (`partC_rank.h`) — Augmented BST (`leftSize`) vs. Alternatives

| Alternative | Insert | `count <= x` | `k-th smallest` | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **BST with `leftSize` (Chosen)** | $O(h)$ | $O(h)$ | $O(h)$ | Best choice: handles **both** rank queries dynamically on any integer input. |
| Unsorted list | $O(1)$ | $O(n)$ | $O(n \log n)$ | Rejected: must scan or re-sort on every query. |
| Sorted array | $O(n)$ | $O(\log n)$ | $O(1)$ | Rejected: inserting in sorted order takes $O(n)$ shifts. |
| Fixed prefix sum array | $O(1)$ | $O(1)$ | $O(K)$ | Rejected for general ranks: only works on small fixed ranges like `0..10`. |

**Honest note & upgrade:** Sending equal values right keeps insertion simple and matches the case study rules. In production with many duplicates or sorted input, an **AVL/Red-Black tree** (or storing a frequency counter per node) keeps height strictly $O(\log n)$.

**Real-world use:** Real-time leaderboards (Kahoot, contest rankings) and database index order statistics.

---

## Part D (`partD_range.h`) — Prefix Sums vs. Alternatives

| Alternative | Insert | Range `[a, b]` | Space | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Count Array + Prefix Sum (Chosen)** | $O(1)$ | $O(1)$ | $O(11)$ | Best choice: instant constant-time range totals for fixed survey scale `0..10`. |
| Linear scan | $O(1)$ | $O(n)$ | $O(n)$ | Rejected: re-reads every answer on every range query. |
| Segment / Fenwick Tree | $O(\log K)$ | $O(\log K)$ | $O(K)$ | Rejected: unnecessary complexity when $K = 11$ is tiny and fixed. |

**Safety:** Out-of-range answers (like `-5` or `15`) are safely ignored in `count[0..10]` with a clear note, and invalid ranges (`a > b`) are rejected cleanly.

**Real-world use:** Rating histograms (0–10 NPS scores, star ratings) and live poll bucket summaries.
