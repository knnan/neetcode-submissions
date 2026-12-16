# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def h(node):
            nonlocal diameter
            
            if node is None:
                return -1

            left = h(node.left)
            right = h(node.right)
            
            diameter =  max(diameter, left + right + 2)

            return 1 + max(left ,right)
        h(root)
        return diameter
            

        