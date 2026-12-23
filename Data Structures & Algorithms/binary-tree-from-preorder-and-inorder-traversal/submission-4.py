# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {val:i for i,val in enumerate(inorder)}
        index = 0

        def build(l,r):
            nonlocal index
            if l > r:
                return None
            rootVal = preorder[index]
            
            
            index += 1
            node = TreeNode(rootVal)
            
           

            idx = pos[rootVal]
            
         

            node.left = build(l,idx-1)
            node.right = build(idx+1,r)
            
            return node
        return build(0,len(inorder)-1)



        