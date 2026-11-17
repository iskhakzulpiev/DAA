# 7. Invert Binary Tree

## 1. Problem
Invert a binary tree (mirror image: swap every left child with its right child).

## 2. Approach
We use recursion. 
- For every node, we swap its left child and right child.
- Then we do the same for the left subtree and right subtree.

### Example Tracing
Tree: `[4, 2, 7]` (Root 4, left 2, right 7)
1. At root `4`, swap left (`2`) and right (`7`). Now left is `7`, right is `2`.
2. Recursively invert left (`7`) and right (`2`).
3. Return root `4`.

### Challenges Faced
At first, I swapped them without storing recursive calls correctly, which lost node references. Doing it in one line (`root.left, root.right = ...`) fixed it cleanly in Python.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** Every node is visited and swapped once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Iterative BFS/Queue approach can also invert the tree level by level with the same $O(n)$ time complexity.