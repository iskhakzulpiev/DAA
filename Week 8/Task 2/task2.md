# 2. Range Sum of BST

## 1. Problem
Given the root of a Binary Search Tree and two numbers `low` and `high`, find the sum of all node values that are between `low` and `high` (inclusive).

## 2. Approach
We use recursion and BST properties to skip branches that cannot have values in `[low, high]`.
- If the current node's value is between `low` and `high`, add it to `total`.
- If `root.val > low`, there could be valid values in the left subtree, so check left.
- If `root.val < high`, there could be valid values in the right subtree, so check right.

### Example Tracing
Tree: `[10, 5, 15, 3, 7, null, 18]`, `low = 7`, `high = 15`
1. At root `10`: `10` is in `[7, 15]`, so `total = 10`.
2. Go left to `5`: `5` is not in range. Since `5 <= 7`, we do not need to go left to `3`, and we go right to `7` (`7` is in range, add `7`).
3. Go right from `10` to `15`: `15` is in range, add `15`. Since `15 >= 15`, we do not need to go right to `18`.
4. Total sum = `10 + 7 + 15 = 32`.

### Challenges Faced
At first, I visited every single node in the tree. Adding the `root.val > low` and `root.val < high` checks avoided unnecessary visits.

## 3. Time Complexity
- **Time Complexity:** $O(n)$ in the worst case, where $n$ is the number of nodes.
- **Explanation:** In the worst case (when most or all nodes are in the range), we visit all $n$ nodes once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Pruning branches with BST bounds already avoids dead subtrees in practice, while keeping $O(n)$ worst-case time.