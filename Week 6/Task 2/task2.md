# 2. Maximum Depth of Binary Tree

## 1. Problem
Find the maximum depth of a binary tree. The depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

## 2. Approach
We use recursion. 
- If the tree is empty (root is None), depth is 0.
- Otherwise, we find the depth of the left subtree and the right subtree.
- The maximum depth is the greater of the two depths, plus 1 (for the current root).

### Example Tracing
Tree: `[3, 9, 20, null, null, 15, 7]`
1. Root is `3`. Calculate left depth (`9` -> depth 1).
2. Calculate right depth (`20` -> has children `15` and `7` -> depth 2).
3. Max of left (1) and right (2) is 2. Add 1 for root `3`. Total depth = 3.

### Challenges Faced
I was confused about how to count the root node. Adding `+ 1` at the end solved it.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit every node once to check its depth.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** No, because we must check every node at least once to find the maximum depth.