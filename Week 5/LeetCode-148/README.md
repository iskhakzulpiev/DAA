# Sort List

## 1. Problem
Given the head of a singly linked list, sort the list in ascending order and return its head.

## 2. Approach
We apply **Merge Sort** directly on linked lists:
1. **Find Middle:** Use fast and slow pointers (`fast` moves 2 steps, `slow` moves 1 step). Break the list into two halves by setting `slow.next = None`.
2. **Recursively Sort:** Call `sortList` on the left half (`head`) and right half (`mid`).
3. **Merge:** Combine the two sorted linked lists using a dummy sentinel node and two pointers.

### Tracing Example
Input list: `4 -> 2 -> 1 -> 3`

- **Find Mid:** `slow` stops at node `2`. `mid` becomes `1`.
- **Split:** List 1 = `4 -> 2`, List 2 = `1 -> 3`
- **Sort List 1:** `4 -> 2` splits to `4` and `2` $\rightarrow$ merges to `2 -> 4`
- **Sort List 2:** `1 -> 3` splits to `1` and `3` $\rightarrow$ merges to `1 -> 3`
- **Merge (`2 -> 4` and `1 -> 3`):**
  - Compare 2 vs 1 $\rightarrow$ link 1
  - Compare 2 vs 3 $\rightarrow$ link 2
  - Compare 4 vs 3 $\rightarrow$ link 3
  - Link remaining 4
- **Output:** `1 -> 2 -> 3 -> 4`

### Challenges Faced
- **Initial Attempt:** Splitting the list using `fast = head` caused an infinite loop on lists of size 2 (e.g., `[2, 1]`) because `slow` pointed to the second element instead of the first, preventing proper halving.
- **Fix:** Initialized `fast = head.next` so `slow` stops right before the mid-point, splitting the list correctly.

## 3. Time Complexity
**Time Complexity:** O(n log n)

**Explanation:** Finding the middle takes $O(n)$ time. Splitting the list $n$ items down to 1 takes $\log n$ levels of recursion. Merging at each level takes $O(n)$ time. Total time complexity is $O(n \log n)$.

## 4. Space Complexity
**Space Complexity:** O(log n)

**Explanation:** Extra memory is used only by the recursive function call stack, which goes up to a maximum depth of $O(\log n)$.

## 5. Reflection / Improvement
- **Is there a more efficient approach?** Time complexity $O(n \log n)$ is optimal.
- **What would you need to change?** An iterative bottom-up Merge Sort could be implemented to remove recursion stack space.
- **What complexity could the improved solution achieve?** Bottom-up Merge Sort reduces space complexity to $O(1)$ while keeping $O(n \log n)$ time.