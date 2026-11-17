# 8. Binary Tree Paths

## 1. Problem
Return all root-to-leaf paths in a binary tree in string format (e.g., `"1->2->5"`).

## 2. Approach
We use Depth-First Search (DFS) with recursion. We carry a string representing the path so far.
- If we reach a leaf node, we add the complete path string to our result list.
- If not, we add `"->"` and continue to left and right children.

### Example Tracing
Tree: `[1, 2, 3, null, 5]`
1. Start at `1`. Path = `"1"`.
2. Go left to `2`. Path becomes `"1->2"`. Since `2` is a leaf, add `"1->2"` to result.
3. Go right to `3`. Path becomes `"1->3"`. Not a leaf, go to child `5`. Path becomes `"1->3->5"`. Add to result.

### Challenges Faced
Handling the arrow (`->`) formatting correctly without adding an extra arrow at the end of the leaf was tricky. I added the arrow only when the node was not a leaf.

## 3. Time Complexity
- **Time Complexity:** $O(n)$
- **Explanation:** We visit every node and construct path strings.

## 4. Reflection / Improvement
- **Is there a more efficient approach?** Using a list for path components and joining them at leaves can be slightly faster for string concatenation in Python.