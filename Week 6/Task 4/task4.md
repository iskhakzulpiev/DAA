# 4. Path Sum

## 1. Problem
Given a binary tree and a target sum, check if the tree has a root-to-leaf path such that adding up all values along the path equals the target sum.

## 2. Approach
We subtract the current node's value from the `targetSum` as we go down. 
- When we reach a leaf node, we check if the remaining target sum equals the leaf node's value.

### Example Tracing
Tree: `[5, 4, 8]`, targetSum = `9`
1. Start at root `5`. Remaining sum = `9 - 5 = 4`.
2. Go to left child `4`. It is a leaf node. Remaining sum = `4 - 4 = 0`.
3. Since it matches and is a leaf, return `True`.

### Challenges Faced
I forgot to check if the node is truly a leaf node (`not root.left and not root.right`). Without this check, a path that stopped early could return true incorrectly.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit each node once in the worst case.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Depth-First Search with recursion is optimal here because we must explore paths to the leaves.