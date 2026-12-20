# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

       
        val = float("-inf")


        def cnt(node,val):

            if node is None:
                return
            nonlocal count



            if node.val >= val:
                count += 1
            
            if node.left: cnt(node.left,max(val,node.val))
            if node.right: cnt(node.right,max(val,node.val))
        
        cnt(root,val)
        return count



                


        