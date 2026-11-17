class Solution:

  def preorderTraversal(self, root: TreeNode) -> list[int]:
    result = []

    def helper(node):
      if not node:
        return
      result.append(node.val)
      helper(node.left)
      helper(node.right)

    helper(root)
    return result