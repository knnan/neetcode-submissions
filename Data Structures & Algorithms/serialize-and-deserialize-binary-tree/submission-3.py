# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        st = []

        def dfs(node):
            nonlocal st
            if node is None:
                st.append("N")
                return
            val = str(node.val)
            
            st.append(f"{len(val)}:{val}")
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        ans =  "".join(st)
        print(f"{ans=}")
        return ans

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        i = 0

        def dfs():
            nonlocal i

            if i >= len(data):
                return
            if data[i] == "N":
                i += 1
                return None


            size = ""

            while data[i] != ":":
                size += data[i]
                i += 1
            
            size = int(size)
            val =data[i+1:i+1 + size]

 
           
            
            node = TreeNode(int(val))
            i = i + 1 + size


            left = dfs()
            right = dfs()
            node.left = left
            node.right = right

            return node
        return dfs()

            

