#include <cmath>
#include <iostream>
#include <sstream>
#include <string>

// Include the 4 team parts (one file per team member)
#include "partA_median.h" // Part A: Running Median (Two Heaps)
#include "partB_mode.h"   // Part B: Most Common Answer (Hash Table)
#include "partC_rank.h"   // Part C: Rank Finder (Augmented BST)
#include "partD_range.h"  // Part D: Range Report (Prefix Sums)

// ============================================================
// WHOLE TEAM — INTEGRATION (Simple Menu-Driven Program)
// Runs all 4 parts together on the exact same survey responses.
// Author: Vishal Pandey | Roll No: 150096725178
// ============================================================

// Format median cleanly: 5 instead of 5.000000, 5.5 stays 5.5
void printMedian(double m) {
    if (std::fabs(m - std::round(m)) < 1e-9) {
        std::cout << static_cast<long long>(std::llround(m));
    } else {
        std::cout << m;
    }
}

// Proper ordinal suffix: 1st, 2nd, 3rd, 4th, 11th...
std::string ordinal(int k) {
    int lastTwo = k % 100;
    if (lastTwo >= 11 && lastTwo <= 13) return std::to_string(k) + "th";
    if (k % 10 == 1) return std::to_string(k) + "st";
    if (k % 10 == 2) return std::to_string(k) + "nd";
    if (k % 10 == 3) return std::to_string(k) + "rd";
    return std::to_string(k) + "th";
}

// Safely parse a line into an integer (avoids cin infinite loop on bad input)
bool readInt(const std::string& prompt, int& value) {
    std::string line;
    std::cout << prompt;
    if (!std::getline(std::cin, line)) return false;
    std::istringstream iss(line);
    char extra;
    if (!(iss >> value) || (iss >> extra)) {
        std::cout << "  [Error] Invalid integer input.\n";
        return false;
    }
    return true;
}

// Send one response to ALL FOUR parts together
void addToAllParts(int x, RunningMedian& median, ModeTracker& mode,
                   RankBST& rank, RangeReport& range) {
    median.add(x);
    mode.add(x);
    rank.insert(x);
    bool inRange = range.add(x);
    if (!inRange) {
        std::cout << "  [Note] " << x
                  << " is outside [0, 10]; saved in Parts A, B, C (skipped in Part D).\n";
    }
}

// Reset ALL FOUR parts together
void resetAllParts(RunningMedian& median, ModeTracker& mode,
                   RankBST& rank, RangeReport& range) {
    median.reset();
    mode.reset();
    rank.reset();
    range.reset();
}

// Run official sample input from case study sheet
void runSampleCase(RunningMedian& median, ModeTracker& mode,
                   RankBST& rank, RangeReport& range) {
    int sample[] = {5, 3, 8, 3, 9, 6, 3};
    int n = 7;

    resetAllParts(median, mode, rank, range);

    std::cout << "\n=== Sample Case ===\n";
    std::cout << "Responses in order: 5, 3, 8, 3, 9, 6, 3\n";
    std::cout << "Median after each response: ";
    for (int i = 0; i < n; i++) {
        addToAllParts(sample[i], median, mode, rank, range);
        if (i > 0) std::cout << ", ";
        printMedian(median.getMedian());
    }
    std::cout << "\n";

    std::cout << "Most common answer: " << mode.getMode()
              << " (given " << mode.getModeCount() << " times)\n";

    std::cout << "Responses that are <= 6: " << rank.countLessOrEqual(6) << "\n";

    int third = 0, fifth = 0;
    rank.kthSmallest(3, third);
    rank.kthSmallest(5, fifth);
    std::cout << "3rd smallest = " << third << "; 5th smallest = " << fifth << "\n";

    int inRange = 0;
    range.query(5, 8, inRange);
    std::cout << "Responses between 5 and 8 (inclusive): " << inRange << "\n";
}

void showMenu(int count) {
    std::cout << "\n--- Main Menu (Responses: " << count << ") ---\n";
    std::cout << "1. Add one response\n";
    std::cout << "2. Add multiple responses (batch)\n";
    std::cout << "3. Run sample case (5, 3, 8, 3, 9, 6, 3)\n";
    std::cout << "4. Part A: Running Median\n";
    std::cout << "5. Part B: Most Common Answer\n";
    std::cout << "6. Part C: Count responses <= x\n";
    std::cout << "7. Part C: Find k-th smallest\n";
    std::cout << "8. Part D: Range Report [a, b] (0 to 10)\n";
    std::cout << "9. Reset all data\n";
    std::cout << "0. Exit\n";
}

int main() {
    RunningMedian median; // Part A (Member 1)
    ModeTracker mode;     // Part B (Member 2)
    RankBST rank;         // Part C (Member 3)
    RangeReport range;    // Part D (Member 4)

    std::cout << "========================================================\n";
    std::cout << "  PulsePoll - Live Survey Statistics Engine (Case #2)   \n";
    std::cout << "  Author: Vishal Pandey  |  Roll No: 150096725178       \n";
    std::cout << "========================================================\n";

    while (true) {
        showMenu(rank.size());
        std::string choiceLine;
        std::cout << "Enter choice: ";
        if (!std::getline(std::cin, choiceLine)) break;

        std::istringstream css(choiceLine);
        int choice = -1;
        char extra;
        if (!(css >> choice) || (css >> extra)) {
            std::cout << "  [Error] Enter a valid menu number (0 to 9).\n";
            continue;
        }

        if (choice == 0) {
            std::cout << "Goodbye!\n";
            break;
        }

        switch (choice) {
            case 1: {
                int x;
                if (!readInt("Enter response: ", x)) break;
                addToAllParts(x, median, mode, rank, range);
                std::cout << "  Added " << x << ". Running median = ";
                printMedian(median.getMedian());
                std::cout << "\n";
                break;
            }
            case 2: {
                std::cout << "Enter integers (space or comma separated): ";
                std::string line;
                if (!std::getline(std::cin, line)) break;
                for (char& ch : line) {
                    if (ch == ',') ch = ' ';
                }
                std::istringstream iss(line);
                std::string tok;
                int added = 0;
                std::cout << "  Medians: ";
                while (iss >> tok) {
                    std::istringstream tss(tok);
                    int x;
                    char e;
                    if (!(tss >> x) || (tss >> e)) continue;
                    addToAllParts(x, median, mode, rank, range);
                    if (added > 0) std::cout << ", ";
                    printMedian(median.getMedian());
                    added++;
                }
                std::cout << (added == 0 ? "(none added)\n" : "\n");
                break;
            }
            case 3:
                runSampleCase(median, mode, rank, range);
                break;
            case 4:
                if (!median.hasData()) {
                    std::cout << "  No responses yet.\n";
                } else {
                    std::cout << "  Current median: ";
                    printMedian(median.getMedian());
                    std::cout << " (maxHeap: " << median.smallHalfSize()
                              << ", minHeap: " << median.largeHalfSize() << ")\n";
                }
                break;
            case 5:
                if (!mode.hasData()) {
                    std::cout << "  No responses yet.\n";
                } else {
                    std::cout << "  Most common answer: " << mode.getMode()
                              << " (given " << mode.getModeCount()
                              << (mode.getModeCount() == 1 ? " time)\n" : " times)\n");
                }
                break;
            case 6: {
                if (rank.empty()) {
                    std::cout << "  No responses yet. Count <= x is 0.\n";
                    break;
                }
                int x;
                if (!readInt("Enter x: ", x)) break;
                std::cout << "  Responses that are <= " << x << ": "
                          << rank.countLessOrEqual(x) << "\n";
                break;
            }
            case 7: {
                if (rank.empty()) {
                    std::cout << "  No responses yet.\n";
                    break;
                }
                int k;
                if (!readInt("Enter k (1 to " + std::to_string(rank.size()) + "): ", k)) break;
                int result = 0;
                if (!rank.kthSmallest(k, result)) {
                    std::cout << "  [Error] k is out of range (valid: 1 to "
                              << rank.size() << ").\n";
                } else {
                    std::cout << "  " << ordinal(k) << " smallest = " << result << "\n";
                }
                break;
            }
            case 8: {
                int a, b;
                if (!readInt("Enter lower bound a: ", a)) break;
                if (!readInt("Enter upper bound b: ", b)) break;
                int result = 0;
                if (!range.query(a, b, result)) {
                    std::cout << "  [Error] Invalid range: a must be <= b.\n";
                } else {
                    std::cout << "  Responses between " << a << " and " << b
                              << " (inclusive): " << result << "\n";
                    range.printTable();
                }
                break;
            }
            case 9:
                resetAllParts(median, mode, rank, range);
                std::cout << "  All data cleared.\n";
                break;
            default:
                std::cout << "  [Error] Unknown choice. Enter 0 to 9.\n";
                break;
        }
    }
    return 0;
}
