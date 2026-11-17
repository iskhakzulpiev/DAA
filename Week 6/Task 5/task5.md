# 5. Binary Tree Preorder Traversal

## 1. Problem
Return the preorder traversal of a binary tree's nodes' values (Root, Left, Right).

## 2. Approach
We use recursion.
- First, we add the root node value to the result list.
- Then, we recursively traverse the left subtree.
- Finally, we recursively traverse the right subtree.

### Example Tracing
Tree: `[1, null, 2, 3]`
1. Visit root `1`. Add `1`. Result: `[1]`
2. Go left (None).
3. Go right to `2`. Visit `2`. Add `2`. Result: `[1, 2]`
4. Go to `2`'s left child `3`. Visit `3`. Add `3`. Result: `[1, 2, 3]`

### Challenges Faced
It was very similar to Inorder traversal, I just had to change the order of `result.append(node.val)` to happen before visiting the children.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** Every node is visited once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** An iterative approach using a stack can avoid recursion overhead, but time complexity remains $O(n)$.