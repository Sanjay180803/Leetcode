# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, path_max):
            if node is None:
                return 0

            good = 1 if node.val >= path_max else 0

            path_max = max(path_max, node.val)

            left_good = dfs(node.left, path_max)
            right_good = dfs(node.right, path_max)

            return good + left_good + right_good

        return dfs(root, float("-inf"))