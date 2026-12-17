# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        


        def lca(node):
            if node is None:
                return node

            if node is p or node is q:
                return node

            
            l = lca(node.left)
            r = lca(node.right)

            if l and r:
                return node
            return l or r

        return lca(root)

        
