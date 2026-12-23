#ifndef PART_D_RANGE_H
#define PART_D_RANGE_H

#include <iomanip>
#include <iostream>

// ============================================================
// PART D (Team Member 4): Range Report using Prefix Sums
//   - Keeps count[v] for survey answers v = 0 to 10
//   - Builds prefix[0..10] when a report is asked for
//   - Answers "how many answered a to b (inclusive)" in O(1)
// ============================================================

class RangeReport {
public:
    static const int MIN_VAL = 0;
    static const int MAX_VAL = 10;
    static const int SIZE = 11; // Values 0..10

private:
    int count[SIZE];
    int prefix[SIZE];
    bool prefixReady;
    int outOfRangeCount;

public:
    RangeReport() {
        reset();
    }

    // Returns false if value is outside 0..10 (safely ignored in count[])
    bool add(int value) {
        if (value < MIN_VAL || value > MAX_VAL) {
            outOfRangeCount++;
            return false;
        }
        count[value]++;
        prefixReady = false; // Prefix sum must be rebuilt on next query
        return true;
    }

    // Build prefix sum array when a report is asked for
    void buildPrefix() {
        if (prefixReady) return;
        prefix[0] = count[0];
        for (int i = 1; i < SIZE; i++) {
            prefix[i] = prefix[i - 1] + count[i];
        }
        prefixReady = true;
    }

    // Answer how many responses are between a and b (inclusive) in O(1)
    // Returns false if a > b (invalid range)
    bool query(int a, int b, int& result) {
        if (a > b) {
            return false;
        }
        buildPrefix();

        if (b < MIN_VAL || a > MAX_VAL) {
            result = 0;
            return true;
        }
        if (a < MIN_VAL) a = MIN_VAL;
        if (b > MAX_VAL) b = MAX_VAL;

        result = (a == 0) ? prefix[b] : (prefix[b] - prefix[a - 1]);
        return true;
    }

    void printTable() {
        buildPrefix();
        std::cout << "  Value  : ";
        for (int i = 0; i < SIZE; i++) std::cout << std::setw(3) << i;
        std::cout << "\n  Count  : ";
        for (int i = 0; i < SIZE; i++) std::cout << std::setw(3) << count[i];
        std::cout << "\n  Prefix : ";
        for (int i = 0; i < SIZE; i++) std::cout << std::setw(3) << prefix[i];
        std::cout << "\n";
        if (outOfRangeCount > 0) {
            std::cout << "  [Note] " << outOfRangeCount
                      << " response(s) outside [0, 10] skipped in Range Report.\n";
        }
    }

    int getOutOfRangeCount() const { return outOfRangeCount; }

    void reset() {
        for (int i = 0; i < SIZE; i++) {
            count[i] = 0;
            prefix[i] = 0;
        }
        prefixReady = true;
        outOfRangeCount = 0;
    }
};

#endif
