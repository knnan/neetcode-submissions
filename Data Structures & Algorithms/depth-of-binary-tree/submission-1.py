# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:


        

        def h(node):
            maxDepth = 0
            if node is None:
                return 0
            
            q = deque([node])

            while q:
                for _ in range(len(q)):
                    cur = q.popleft()
                    if cur.left : q.append(cur.left)
                    if cur.right: q.append(cur.right)
                maxDepth += 1
            return maxDepth
        return h(root)

        