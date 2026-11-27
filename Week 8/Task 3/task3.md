# 3. Convert Sorted Array to Binary Search Tree

## 1. Problem
Given an integer array `nums` sorted in ascending order, convert it into a height-balanced Binary Search Tree (where the depths of the two subtrees of every node never differ by more than 1).

## 2. Approach
Because the array is already sorted, the middle element is a great root.
- Left of the middle becomes the left subtree (smaller values).
- Right of the middle becomes the right subtree (larger values).
- Repeat this recursively for the left and right parts until the list is empty.

### Example Tracing
Input: `nums = [-10, -3, 0, 5, 9]`
1. Middle index is `2`, value is `0`. Root is `0`.
2. Left slice `[-10, -3]` -> middle is `-3` (left child of `0`), with left child `-10`.
3. Right slice `[5, 9]` -> middle is `9` (right child of `0`), with left child `5`.

### Challenges Faced
I first tried picking the first element as the root, which created a skewed line instead of a balanced tree. Picking the middle element (`len(nums) // 2`) kept the tree balanced.

## 3. Time Complexity
- **Time Complexity:** $O(n)$, where $n$ is the length of `nums`.
- **Explanation:** We create one tree node for each element in the array once.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Passing `left` and `right` index pointers instead of slicing lists (`nums[:mid]`) avoids copying sub-arrays and saves extra memory while keeping $O(n)$ time complexity.