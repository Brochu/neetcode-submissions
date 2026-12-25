# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = ""

        def dfs(n):
            nonlocal out

            if n is None:
                out += "N,"
                return

            out += f"{str(n.val)},"
            dfs(n.left)
            dfs(n.right)

        dfs(root)
        return out
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        idx = 0
        elems =  data.split(",")[:-1] # Ignore last empty
        def dfs() -> Optional[TreeNode]:
            nonlocal idx
            if elems[idx] == 'N' or idx >= len(elems):
                idx += 1
                return None

            node = TreeNode()
            node.val = int(elems[idx])
            idx += 1
            node.left = dfs()
            node.right = dfs()

            return node
        
        return dfs()