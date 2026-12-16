# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        isBalanced = True

        def h(node):
            nonlocal isBalanced
            if node is None:
                return -1
            
            l = h(node.left)
            r = h(node.right)

            if isBalanced == False:
                return

            if abs(r - l) > 1:
                isBalanced = False
            return 1 + max(l,r)
        h(root)
        return isBalanced