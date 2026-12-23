#ifndef PART_C_RANK_H
#define PART_C_RANK_H

#include <vector>

// ============================================================
// PART C (Team Member 3): Rank Finder (Augmented BST)
//   - Each node stores value and leftSize (nodes in left subtree)
//   - Equal values go RIGHT
//   - Supports:
//       1) countLessOrEqual(x) -> how many responses <= x
//       2) kthSmallest(k)      -> what is the k-th smallest value
// ============================================================

class RankBST {
private:
    struct Node {
        int value;
        int leftSize; // Number of nodes in the left subtree
        Node* left;
        Node* right;

        explicit Node(int v)
            : value(v), leftSize(0), left(nullptr), right(nullptr) {}
    };

    Node* root;
    int totalCount;

public:
    RankBST() : root(nullptr), totalCount(0) {}

    ~RankBST() {
        reset();
    }

    RankBST(const RankBST&) = delete;
    RankBST& operator=(const RankBST&) = delete;

    // Insert value: equal values go right; add 1 to leftSize when going left
    void insert(int value) {
        Node* newNode = new Node(value);
        totalCount++;

        if (root == nullptr) {
            root = newNode;
            return;
        }

        Node* curr = root;
        while (true) {
            if (value < curr->value) {
                curr->leftSize++; // One more node added to left subtree
                if (curr->left == nullptr) {
                    curr->left = newNode;
                    return;
                }
                curr = curr->left;
            } else {
                // Equal values go right
                if (curr->right == nullptr) {
                    curr->right = newNode;
                    return;
                }
                curr = curr->right;
            }
        }
    }

    // Count how many responses are <= x
    int countLessOrEqual(int x) const {
        int count = 0;
        Node* curr = root;

        while (curr != nullptr) {
            if (curr->value <= x) {
                count += curr->leftSize + 1; // Left subtree + this node
                curr = curr->right;
            } else {
                curr = curr->left;
            }
        }
        return count;
    }

    // Find k-th smallest response (1-indexed). Returns false if k is invalid.
    bool kthSmallest(int k, int& result) const {
        if (k < 1 || k > totalCount) {
            return false;
        }

        Node* curr = root;
        while (curr != nullptr) {
            int rankHere = curr->leftSize + 1;
            if (k == rankHere) {
                result = curr->value;
                return true;
            } else if (k < rankHere) {
                curr = curr->left;
            } else {
                k -= rankHere;
                curr = curr->right;
            }
        }
        return false;
    }

    int size() const { return totalCount; }
    bool empty() const { return totalCount == 0; }

    // Free all nodes iteratively (safe even for very tall/skewed trees)
    void reset() {
        if (root == nullptr) return;
        std::vector<Node*> stack;
        stack.push_back(root);
        while (!stack.empty()) {
            Node* node = stack.back();
            stack.pop_back();
            if (node->left) stack.push_back(node->left);
            if (node->right) stack.push_back(node->right);
            delete node;
        }
        root = nullptr;
        totalCount = 0;
    }
};

#endif
