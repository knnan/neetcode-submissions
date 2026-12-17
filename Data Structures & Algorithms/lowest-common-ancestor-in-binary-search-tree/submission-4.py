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

            if l and q:
                return node
            return l or q

        # return lca(root)

        

        def find(node):
            if node is None:                   # rule 1
                return None
            if node is p or node is q:         # rule 2
                return node

            left = find(node.left)
            right = find(node.right)

            if left and right:                 # rule 3: one on each side
                return node
            return left or right               # rule 4

        return find(root)
        