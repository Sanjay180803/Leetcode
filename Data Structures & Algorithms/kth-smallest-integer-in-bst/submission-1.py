# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root, k):
        self.count = 0
        self.answer = None

        def inorder(node):
            if node is None or self.answer is not None:
                return

            inorder(node.left)

            # Stop if the answer was found in the left subtree.
            if self.answer is not None:
                return

            self.count += 1

            if self.count == k:
                self.answer = node.val
                return

            inorder(node.right)
        inorder(root)
        return self.answer