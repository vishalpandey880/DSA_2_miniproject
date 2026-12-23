#ifndef PART_A_MEDIAN_H
#define PART_A_MEDIAN_H

#include <utility>
#include <vector>

// ============================================================
// PART A (Team Member 1): Running Median using Two Heaps
//   - maxHeap stores the smaller half of responses
//   - minHeap stores the larger half of responses
//   - Note: std::vector is used ONLY as a plain dynamic array.
//     Heap operations (siftUp, siftDown) are written manually.
// ============================================================

class SimpleHeap {
private:
    std::vector<int> arr; // Plain array storage (NO priority_queue used)
    bool isMax;           // true = MaxHeap, false = MinHeap

    bool goesBefore(int a, int b) const {
        return isMax ? (a > b) : (a < b);
    }

    void siftUp(int i) {
        while (i > 0) {
            int parent = (i - 1) / 2;
            if (goesBefore(arr[i], arr[parent])) {
                std::swap(arr[i], arr[parent]);
                i = parent;
            } else {
                break;
            }
        }
    }

    void siftDown(int i) {
        int n = static_cast<int>(arr.size());
        while (true) {
            int left = 2 * i + 1;
            int right = 2 * i + 2;
            int best = i;

            if (left < n && goesBefore(arr[left], arr[best])) best = left;
            if (right < n && goesBefore(arr[right], arr[best])) best = right;

            if (best != i) {
                std::swap(arr[i], arr[best]);
                i = best;
            } else {
                break;
            }
        }
    }

public:
    explicit SimpleHeap(bool isMaxHeap) : isMax(isMaxHeap) {}

    void push(int value) {
        arr.push_back(value);
        siftUp(static_cast<int>(arr.size()) - 1);
    }

    int pop() {
        int topVal = arr[0];
        arr[0] = arr.back();
        arr.pop_back();
        if (!arr.empty()) siftDown(0);
        return topVal;
    }

    int top() const { return arr[0]; }
    int size() const { return static_cast<int>(arr.size()); }
    bool empty() const { return arr.empty(); }
    void clear() { arr.clear(); }
};

class RunningMedian {
private:
    SimpleHeap maxHeap; // Smaller half
    SimpleHeap minHeap; // Larger half

public:
    RunningMedian() : maxHeap(true), minHeap(false) {}

    // Insert one response and rebalance heaps so sizes differ by at most 1
    void add(int value) {
        if (maxHeap.empty() || value <= maxHeap.top()) {
            maxHeap.push(value);
        } else {
            minHeap.push(value);
        }

        // Move one element across if heaps are unbalanced
        if (maxHeap.size() > minHeap.size() + 1) {
            minHeap.push(maxHeap.pop());
        } else if (minHeap.size() > maxHeap.size() + 1) {
            maxHeap.push(minHeap.pop());
        }
    }

    bool hasData() const {
        return !maxHeap.empty() || !minHeap.empty();
    }

    // Median = top of bigger heap, or average of both tops if sizes match
    double getMedian() const {
        if (maxHeap.size() > minHeap.size()) {
            return maxHeap.top();
        }
        if (minHeap.size() > maxHeap.size()) {
            return minHeap.top();
        }
        // Overflow-safe average of the two middle values
        return maxHeap.top() / 2.0 + minHeap.top() / 2.0;
    }

    int smallHalfSize() const { return maxHeap.size(); }
    int largeHalfSize() const { return minHeap.size(); }

    void reset() {
        maxHeap.clear();
        minHeap.clear();
    }
};

#endif
