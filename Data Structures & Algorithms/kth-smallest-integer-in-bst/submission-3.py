# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        kth = None
        m = k

        def pre(node):
            nonlocal m
            nonlocal kth

            if node is None:
                return
            
        
            
            pre(node.left)
            if m:
                kth = node.val
                m -= 1
            else:
                return
            pre(node.right)
            
        pre(root)
        return kth
            
            
            
        