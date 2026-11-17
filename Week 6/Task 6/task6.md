# 6. Binary Tree Postorder Traversal

## 1. Problem
Return the postorder traversal of a binary tree's nodes' values (Left, Right, Root).

## 2. Approach
We use recursion.
- First, traverse the left subtree.
- Second, traverse the right subtree.
- Finally, add the root node value.

### Example Tracing
Tree: `[1, null, 2, 3]`
1. Start at `1`, go left (None).
2. Go right to `2`, go left to `3`.
3. Visit `3` (no children). Add `3`. Result: `[3]`
4. Visit `2`. Add `2`. Result: `[3, 2]`
5. Visit `1`. Add `1`. Result: `[3, 2, 1]`

### Challenges Faced
Keeping track of the visiting order was tricky at first, but remembering "Root is last" made postorder easy.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit each node once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** An iterative stack solution can be used, but recursion is simple and clean.