#include <cassert>
#include <cmath>
#include <iostream>
#include <limits>

#include "../src/partA_median.h"
#include "../src/partB_mode.h"
#include "../src/partC_rank.h"
#include "../src/partD_range.h"

// Simple test program checking the official sample + 2 edge cases per part.
int main() {
    std::cout << "=== PulsePoll Simple 4-Part Test Suite ===\n";

    // 1. Official Sample Case: 5, 3, 8, 3, 9, 6, 3
    {
        RunningMedian med;
        ModeTracker mode;
        RankBST rank;
        RangeReport range;

        int inputs[] = {5, 3, 8, 3, 9, 6, 3};
        double expected[] = {5, 4, 5, 4, 5, 5.5, 5};
        for (int i = 0; i < 7; i++) {
            med.add(inputs[i]);
            mode.add(inputs[i]);
            rank.insert(inputs[i]);
            assert(range.add(inputs[i]));
            assert(std::fabs(med.getMedian() - expected[i]) < 1e-9);
        }
        assert(mode.getMode() == 3 && mode.getModeCount() == 3);
        assert(rank.countLessOrEqual(6) == 5);
        int k3 = 0, k5 = 0, r58 = 0;
        assert(rank.kthSmallest(3, k3) && k3 == 3);
        assert(rank.kthSmallest(5, k5) && k5 == 6);
        assert(range.query(5, 8, r58) && r58 == 3);
        std::cout << "1. Official Sample Case (5,3,8,3,9,6,3)... PASS\n";
    }

    // 2. Part A Edge Cases: (a) empty & single, (b) INT_MAX & negatives
    {
        RunningMedian rm;
        assert(!rm.hasData());
        rm.add(7);
        assert(rm.hasData() && std::fabs(rm.getMedian() - 7.0) < 1e-9);

        rm.reset();
        int big = std::numeric_limits<int>::max();
        rm.add(big);
        rm.add(big);
        assert(std::fabs(rm.getMedian() - static_cast<double>(big)) < 1e-6);

        rm.reset();
        rm.add(-10); rm.add(-2); rm.add(4); rm.add(10); rm.add(-5);
        assert(std::fabs(rm.getMedian() - (-2.0)) < 1e-9);
        std::cout << "2. Part A Edge Cases (Empty/Single, INT_MAX/Negatives)... PASS\n";
    }

    // 3. Part B Edge Cases: (a) empty & ties, (b) negatives & INT_MIN
    {
        ModeTracker mt;
        assert(!mt.hasData());
        mt.add(4); mt.add(7); mt.add(2);
        assert(mt.getMode() == 4 && mt.getModeCount() == 1);
        mt.add(7);
        assert(mt.getMode() == 7 && mt.getModeCount() == 2);

        mt.reset();
        mt.add(std::numeric_limits<int>::min());
        mt.add(std::numeric_limits<int>::min());
        mt.add(-3); mt.add(-3); mt.add(-3);
        assert(mt.getMode() == -3 && mt.getModeCount() == 3);
        std::cout << "3. Part B Edge Cases (Empty/Ties, Negatives/INT_MIN)... PASS\n";
    }

    // 4. Part C Edge Cases: (a) empty & invalid k, (b) duplicates & extreme x
    {
        RankBST bst;
        int val = 0;
        assert(bst.countLessOrEqual(5) == 0);
        assert(!bst.kthSmallest(1, val));

        bst.insert(5); bst.insert(5); bst.insert(5); bst.insert(2);
        assert(!bst.kthSmallest(0, val));
        assert(!bst.kthSmallest(5, val));
        assert(bst.kthSmallest(1, val) && val == 2);
        assert(bst.kthSmallest(4, val) && val == 5);
        assert(bst.countLessOrEqual(1) == 0);
        assert(bst.countLessOrEqual(5) == 4);
        assert(bst.countLessOrEqual(100) == 4);
        std::cout << "4. Part C Edge Cases (Empty/Invalid k, Duplicates/Extreme x)... PASS\n";
    }

    // 5. Part D Edge Cases: (a) empty & a>b, (b) out-of-range & boundary queries
    {
        RangeReport rr;
        int ans = 0;
        assert(rr.query(0, 10, ans) && ans == 0);
        assert(!rr.query(8, 3, ans));

        assert(!rr.add(-5));
        assert(!rr.add(15));
        assert(rr.getOutOfRangeCount() == 2);
        assert(rr.add(0) && rr.add(0) && rr.add(10));
        assert(rr.query(0, 0, ans) && ans == 2);
        assert(rr.query(10, 10, ans) && ans == 1);
        assert(rr.query(-3, 5, ans) && ans == 2);
        assert(rr.query(11, 20, ans) && ans == 0);
        assert(rr.query(0, 10, ans) && ans == 3);
        std::cout << "5. Part D Edge Cases (Empty/a>b, Out-of-Range/Bounds)... PASS\n";
    }

    std::cout << "------------------------------------------\n";
    std::cout << "Result: ALL TESTS PASSED!\n";
    return 0;
}
