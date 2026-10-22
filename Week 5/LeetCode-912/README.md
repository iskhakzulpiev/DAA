# Sort an Array

## 1. Problem
Given an array of integers `nums`, sort the array in ascending order and return it without using built-in sorting methods.

## 2. Approach
We use the **Merge Sort** (Divide and Conquer) algorithm:
1. **Divide:** Split the array into two halves at index `mid = len(nums) // 2`.
2. **Conquer:** Recursively call `sortArray` on the left and right halves until sub-arrays have size $1$ or $0$.
3. **Combine:** Merge the two sorted sub-arrays into a single sorted array by comparing elements one by one with two pointers.

### Tracing Example
Input: `nums = [5, 2, 3, 1]`

- **Split 1:** `[5, 2, 3, 1]` $\rightarrow$ Left `[5, 2]`, Right `[3, 1]`
- **Split 2 (Left):** `[5, 2]` $\rightarrow$ `[5]` and `[2]` $\rightarrow$ Merge $\rightarrow$ `[2, 5]`
- **Split 2 (Right):** `[3, 1]` $\rightarrow$ `[3]` and `[1]` $\rightarrow$ Merge $\rightarrow$ `[1, 3]`
- **Final Merge (`[2, 5]` and `[1, 3]`):**
  - Compare 2 vs 1 $\rightarrow$ append 1 (`[1]`)
  - Compare 2 vs 3 $\rightarrow$ append 2 (`[1, 2]`)
  - Compare 5 vs 3 $\rightarrow$ append 3 (`[1, 2, 3]`)
  - Append remaining 5 $\rightarrow$ `[1, 2, 3, 5]`
- **Output:** `[1, 2, 3, 5]`

### Challenges Faced
- **Initial Attempt:** I tried using Bubble Sort and Selection Sort first because they are simple to write.
- **Why It Failed:** Both algorithms run in $O(n^2)$ time. LeetCode test cases have arrays with up to $50,000$ elements, causing a "Time Limit Exceeded" error. Merge Sort was required to achieve $O(n \log n)$ time.

## 3. Time Complexity
**Time Complexity:** O(n log n)

**Explanation:** The array is halved at each step, forming a recursion tree of depth $\log_2 n$. At each level of the tree, merging elements takes $O(n)$ total operations. Multiplying depth by work per level yields $O(n \log n)$ time in all cases (best, average, worst).

## 4. Space Complexity
**Space Complexity:** O(n)

**Explanation:** Merging sub-arrays requires temporary arrays to store sliced left and right parts, using $O(n)$ extra memory.

## 5. Reflection / Improvement
- **Is there a more efficient approach?** Time complexity $O(n \log n)$ is optimal for comparison-based sorting.
- **What would you need to change?** Heap Sort or Quick Sort could be implemented to reduce extra memory.
- **What complexity could the improved solution achieve?** Heap Sort achieves $O(n \log n)$ time with $O(1)$ extra space.