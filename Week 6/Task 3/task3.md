# 3. Minimum Depth of Binary Tree

## 1. Problem
Find the minimum depth, which is the shortest path from the root node down to the nearest leaf node.

## 2. Approach
We use recursion. A leaf node has no left and no right child. 
- If a node only has one child, we must go down the side that exists (not the null side), because a leaf must be a node with no children.

### Example Tracing
Tree: `[1, 2]` (Root 1 has left child 2, no right child)
1. Root is `1`. Left child exists (`2`), but right child is `None`.
2. Because right is `None`, we cannot count it as a leaf path. We recurse on the left child.
3. Result is `minDepth(2) + 1 = 1 + 1 = 2`.

### Challenges Faced
Initially, I just used `min(left, right) + 1`. But if one side was `None`, it returned 0 incorrectly because a `None` child is not a leaf. Adding checks for missing children fixed this.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** In the worst case, we visit all nodes.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Breadth-First Search (BFS) can be faster if the shallowest leaf is close to the root, because BFS stops early when it finds the first leaf.