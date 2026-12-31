class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maximum = float("-inf")

        def maxPath(node):
            if node is None:
                return 0

            # Ignore negative contributions.
            left_sum = max(0, maxPath(node.left))
            right_sum = max(0, maxPath(node.right))

            # Check the path using both sides and this node.
            self.maximum = max(
                self.maximum,
                left_sum + right_sum + node.val
            )

            # Return only one side to extend toward the parent.
            return node.val + max(left_sum, right_sum)

        maxPath(root)
        return self.maximum