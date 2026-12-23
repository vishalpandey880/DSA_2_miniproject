#ifndef PART_B_MODE_H
#define PART_B_MODE_H

// ============================================================
// PART B (Team Member 2): Most Common Answer (Hash Table)
//   - Custom separate-chaining Hash Table: answer -> count
//   - Tracks bestAnswer and bestCount in O(1) as responses arrive
//   - Note: NO std::unordered_map or std::map used.
// ============================================================

class ModeTracker {
private:
    static const int TABLE_SIZE = 101; // Prime number reduces collisions

    struct Node {
        int key;
        int count;
        Node* next;
        Node(int k, int c, Node* n) : key(k), count(c), next(n) {}
    };

    Node* buckets[TABLE_SIZE];
    int bestAnswer;
    int bestCount;
    bool hasAny;

    // Simple hash function that also handles negative numbers safely
    int hashFunc(int key) const {
        long long h = static_cast<long long>(key) % TABLE_SIZE;
        if (h < 0) h += TABLE_SIZE;
        return static_cast<int>(h);
    }

public:
    ModeTracker() : bestAnswer(0), bestCount(0), hasAny(false) {
        for (int i = 0; i < TABLE_SIZE; i++) {
            buckets[i] = nullptr;
        }
    }

    ~ModeTracker() {
        reset();
    }

    ModeTracker(const ModeTracker&) = delete;
    ModeTracker& operator=(const ModeTracker&) = delete;

    // Increase answer's count; update mode if it beats bestCount so far
    void add(int value) {
        int idx = hashFunc(value);
        Node* curr = buckets[idx];
        int newCount = 0;

        while (curr != nullptr) {
            if (curr->key == value) {
                curr->count++;
                newCount = curr->count;
                break;
            }
            curr = curr->next;
        }

        // Key not found -> insert new node at front of bucket chain
        if (curr == nullptr) {
            buckets[idx] = new Node(value, 1, buckets[idx]);
            newCount = 1;
        }

        if (!hasAny || newCount > bestCount) {
            bestAnswer = value;
            bestCount = newCount;
            hasAny = true;
        }
    }

    bool hasData() const { return hasAny; }
    int getMode() const { return bestAnswer; }
    int getModeCount() const { return bestCount; }

    // Clear all linked lists inside the hash table
    void reset() {
        for (int i = 0; i < TABLE_SIZE; i++) {
            Node* curr = buckets[i];
            while (curr != nullptr) {
                Node* next = curr->next;
                delete curr;
                curr = next;
            }
            buckets[i] = nullptr;
        }
        bestAnswer = 0;
        bestCount = 0;
        hasAny = false;
    }
};

#endif
