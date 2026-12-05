# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution:
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        # if node is p or q -> return node
        # dfs bottom up
        def dfs(node):
            if node is None:
                return None
            if node == p or node == q:
                return node
            left = dfs(node.left)
            right = dfs(node.right)
            if left is not None and right is not None:
                return node
            else:
                if left is not None:
                    return left
                return right

        return dfs(root)

        # Time: O(n)
        # Space: O(h)
