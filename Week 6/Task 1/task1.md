# 1. Binary Tree Inorder Traversal

## 1. Problem
We need to visit all nodes in a binary tree in a specific order: Left, Root, then Right. We return the values in a list.

## 2. Approach
We use recursion (a function calling itself). 
- First, we go to the left child as deep as possible.
- Then, we add the current node value to our list.
- Next, we go to the right child.

### Example Tracing
Tree: `[1, null, 2, 3]` (Root 1, right child 2, 2 has left child 3)
1. Start at root `1`. Go left (None).
2. Visit root `1`. Add `1`. Result: `[1]`
3. Go right to `2`.
4. From `2`, go left to `3`.
5. Visit `3`. Add `3`. Result: `[1, 3]`
6. Visit `2`. Add `2`. Result: `[1, 3, 2]`

### Challenges Faced
At first, I forgot to check if a node is `None`. This caused an error. I fixed it by adding `if not node: return`.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit every node in the tree exactly once, where $n$ is the total number of nodes.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Yes, we can use Morris Traversal to use $O(1)$ extra space, but recursion is much simpler to understand and write.