# Complexity Analysis — Live Survey Statistics Engine

**Student:** Vishal Pandey | **Roll Number:** 150096725178
**Case Study:** Group Case Study No. 2 (PulsePoll — Simple 4-Part Code)

---

## 1. Summary Table (Our Code vs. Brute-Force)

Let:
- $n$ = number of responses arrived so far
- $h$ = height of the BST ($O(\log n)$ average, $O(n)$ worst-case if skewed)
- $B = 101$ = number of hash table buckets (`TABLE_SIZE = 101`)
- $K = 11$ = number of valid values in Part D (`0` to `10`)

| Part | File | Operation | Our Time | Brute-Force Time | Our Space |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A** | `partA_median.h` | Add response | $O(\log n)$ | $O(n \log n)$ (re-sort list) | $O(n)$ |
| **A** | `partA_median.h` | Get median | $O(1)$ | $O(n \log n)$ (if unsorted) | $O(n)$ |
| **A** | `partA_median.h` | Total for $n$ arrivals | **$O(n \log n)$** | **$O(n^2 \log n)$** | $O(n)$ |
| **B** | `partB_mode.h` | Add / count response | $O(1)$ avg ($O(n)$ worst) | $O(n)$ scan per arrival | $O(u + B)$ |
| **B** | `partB_mode.h` | Get mode | $O(1)$ | $O(n^2)$ total scans | $O(1)$ extra |
| **C** | `partC_rank.h` | Insert response | $O(h)$ | $O(1)$ append / $O(n)$ sorted insert | $O(n)$ |
| **C** | `partC_rank.h` | `countLessOrEqual(x)` | $O(h)$ | $O(n)$ linear scan | $O(1)$ extra |
| **C** | `partC_rank.h` | `kthSmallest(k)` | $O(h)$ | $O(n \log n)$ sort | $O(1)$ extra |
| **D** | `partD_range.h` | Add response (`0..10`) | $O(1)$ | $O(1)$ append | $O(K) = O(1)$ |
| **D** | `partD_range.h` | Build prefix sum | $O(K) = O(1)$ | N/A | $O(K) = O(1)$ |
| **D** | `partD_range.h` | Range query `[a, b]` | **$O(1)$** | **$O(n)$** linear scan | $O(1)$ extra |

---

## 2. Simple Explanation for Each Part

### Part A — `src/partA_median.h` (Two Heaps)
- **How it stays fast:** New responses only sift up/down a binary heap of height $\log_2(n/2)$. We never sort the full list.
- **Add:** One push ($O(\log n)$) + at most one rebalance move ($O(\log n)$) → **$O(\log n)$**.
- **Median:** Reads only the top element(s) → **$O(1)$**.
- **Space:** Two array-backed heaps hold all $n$ elements → **$O(n)$**.

### Part B — `src/partB_mode.h` (Hash Table, 101 Buckets)
- **How it stays fast:** `hashFunc(key)` jumps straight to bucket `key % 101` (adjusted if negative). We increment the count and immediately update `bestAnswer`/`bestCount` if it beats the max.
- **Add:** Average **$O(1)$** (worst-case $O(n)$ if all keys land in one bucket). Note: for hundreds of lecture-hall responses, 101 prime buckets keep chains very short; production systems can add automatic rehashing for millions of distinct keys.
- **Get Mode:** Returns the stored `bestAnswer` and `bestCount` → **$O(1)$**.
- **Space:** Fixed array of 101 pointers + 1 node per distinct answer → **$O(u + B)$**.

### Part C — `src/partC_rank.h` (Augmented BST with `leftSize`)
- **How it stays fast:** Every node keeps `leftSize`, so both queries skip half the tree at each step instead of scanning every element.
- **Insert / `countLessOrEqual(x)` / `kthSmallest(k)`:** Follow one path from root to leaf → **$O(h)$** ($O(\log n)$ on average, $O(n)$ if skewed or heavily duplicated).
- **Safe Cleanup:** `reset()` uses an explicit stack (no recursion), so even a tall tree won't cause a stack overflow.
- **Space:** One node per response → **$O(n)$**.

### Part D — `src/partD_range.h` (`count[0..10]` + Prefix Sums)
- **How it stays fast:** Because survey answers are between `0` and `10`, we only store 11 counts. `prefix[0..10]` is built only when a query is requested after new inserts.
- **Range `[a, b]`:** Computed in one step: `prefix[b] - prefix[a - 1]` (or `prefix[b]` if `a == 0`) → **$O(1)$**.
- **Space:** Two tiny arrays of size 11 → **$O(K) = O(1)$**.

---

## 3. Why Not Re-Sort Every Time?

For $n = 1{,}000$ live responses in a big auditorium:
- **Re-sorting brute force:** $\approx 1{,}000 \times (1{,}000 \log_2 1{,}000) \approx 10{,}000{,}000$ operations!
- **Two Heaps (Part A):** $\approx 1{,}000 \times \log_2 1{,}000 \approx 10{,}000$ operations (**~1,000× fewer steps!**)
- **Prefix Sum range query (Part D):** **1 subtraction** instead of scanning all 1,000 responses!
