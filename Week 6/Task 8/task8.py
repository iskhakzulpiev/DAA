class Solution:

  def binaryTreePaths(self, root: TreeNode) -> list[str]:
    result = []

    def dfs(node, path):
      if not node:
        return
      current_path = path + str(node.val)
      if not node.left and not node.right:
        result.append(current_path)
      else:
        current_path += "->"
        dfs(node.left, current_path)
        dfs(node.right, current_path)

    dfs(root, "")
    return result