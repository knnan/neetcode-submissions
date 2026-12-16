# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def check(a,b):
            
            if a is None and b is None:
                return True
            if a is None:
                return False
            if b is None:
                return False
            
            if a.val != b.val:
                return False
            
            l = check(a.left,b.left)
            r = check(a.right,b.right)
            return l and r
        return check(p,q)

            
            

        