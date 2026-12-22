# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        isValid = True


        def check(node,low,high):
            if node is None:
                return True

            if not (low < node.val < high):
                return False
            
           

            l = check(node.left,low,node.val)
            r = check(node.right,node.val,high)

            return l and r
        return check(root,float('-inf'),float('inf'))
            


        