class Solution:

  def postorderTraversal(self, root: TreeNode) -> list[int]:
    result = []

    def helper(node):
      if not node:
        return
      helper(node.left)
      helper(node.right)
      result.append(node.val)

    helper(root)
    return result