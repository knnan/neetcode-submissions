# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        def bfs(node):
            res = []

            if node is None:
                return res

            q = deque([node])
            while q:
                level = []
                for _ in range(len(q)):
                    cur = q.popleft()
                    level.append(cur.val)
                    if cur.left: q.append(cur.left)
                    if cur.right: q.append(cur.right)
                
                if level:
                    res.append(level[-1])
            return res
        return bfs(root)        