# 9. Sum of Left Leaves

## 1. Problem
Find the sum of all left leaves in a given binary tree. A leaf is a node with no children. A left leaf is a leaf that is the left child of its parent.

## 2. Approach
We use recursion.
- We check if a node has a left child, and that left child is a leaf (no left and no right children).
- If yes, we add its value to our total sum.
- Then we recursively check all left and right subtrees.

### Example Tracing
Tree: `[3, 9, 20, null, null, 15, 7]`
- Root `3` has left child `9`. `9` has no children, so `9` is a left leaf. Add `9`.
- Root `3` has right child `20`. `20` has left child `15` (a leaf). Add `15`.
- Total sum = `9 + 15 = 24`.

### Challenges Faced
I initially added any left child, not just left *leaves*. I fixed it by checking `not root.left.left and not root.left.right`.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit every node in the tree once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** DFS or BFS traversal can both achieve $O(n)$ time complexity.