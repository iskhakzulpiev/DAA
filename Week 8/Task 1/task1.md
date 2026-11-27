# 1. Search in a Binary Search Tree

## 1. Problem
Given a Binary Search Tree (BST) and a target value `val`, find the node with that value and return the subtree starting from that node. If the value is not in the tree, return `None`.

## 2. Approach
In a Binary Search Tree, left children are smaller than the parent, and right children are larger than the parent.
- If the current node is `None` or equals `val`, return it.
- If `val` is smaller than the current node's value, search the left child.
- If `val` is larger than the current node's value, search the right child.

### Example Tracing
Tree: `[4, 2, 7, 1, 3]`, target `val = 2`
1. Start at root `4`. `2 < 4`, so go left to `2`.
2. At node `2`, `2 == 2`. Return the subtree rooted at `2` (`[2, 1, 3]`).

### Challenges Faced
At first, I checked both left and right subtrees like a normal binary tree. Using the BST rule (`val < root.val` vs `val > root.val`) skipped half the tree and made it much faster.

## 3. Time Complexity
- **Time Complexity:** $O(h)$, where $h$ is the height of the tree. This is $O(\log n)$ for a balanced tree and $O(n)$ in the worst case (a skewed tree).
- **Explanation:** At each step, we move down one level and only follow one branch (left or right).

## 4. Reflection / Improvement
- **Is there a more efficient approach?** An iterative loop (`while root:`) can do the same search without using recursion call stack space, keeping the same time complexity.