# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def check(a,b):
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            
            if a.val != b.val:
                return False
            
            return check(a.left,b.left) and check(a.right,b.right)

        
        res = False
        def isSame(node,target):
            nonlocal res

            if node is None :
                return

            if target is None:
                return
            
            if node.val == target.val and res == False:
                res = check(node,target)
                
                
            
            isSame(node.left,target)
            isSame(node.right,target)
        
        isSame(root,subRoot)
        return res
        


            
        