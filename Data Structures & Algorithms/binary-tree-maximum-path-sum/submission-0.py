# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxsum = float('-inf')

        def pathsum(node):
            nonlocal maxsum
            if node is None:
                return 0

            left = pathsum(node.left)
            right = pathsum(node.right)

            maxsum = max(maxsum,node.val, node.val+left,node.val+right,node.val + left + right)
            return max(node.val,node.val+left,node.val+right)
        pathsum(root)
        return maxsum