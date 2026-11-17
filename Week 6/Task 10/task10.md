# 10. Merge Two Binary Trees

## 1. Problem
Merge two binary trees into a new binary tree. If two nodes overlap, sum their values up. If only one node exists, use that node.

## 2. Approach
We use recursion.
- If `root1` is None, return `root2`.
- If `root2` is None, return `root1`.
- If both exist, add `root2.val` to `root1.val`.
- Then recursively merge their left and right children.

### Example Tracing
Tree 1: `[1, 3, 2]`, Tree 2: `[2, 1, 3]`
1. Root values: `1 + 2 = 3`.
2. Left children: `3 + 1 = 4`.
3. Right children: `2 + 3 = 5`.
4. Merged Root: `[3, 4, 5]`.

### Challenges Faced
At first, I tried to create a brand new tree object, which was complicated. Modifying `root1` directly made the code much simpler and cleaner.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit the overlapping nodes of both trees simultaneously. $n$ is the minimum number of nodes between the two trees.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Modifying `root1` in place uses minimal extra space (only recursion stack space), which is optimal.