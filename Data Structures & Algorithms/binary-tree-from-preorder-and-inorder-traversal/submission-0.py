# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inlookup = { k: i for i, k in enumerate(inorder) }

        self.pindex = 0
        l = 0
        r = len(inorder) - 1
        def dfs(lo: int, hi: int) -> TreeNode:
            if lo > hi:
                return None

            n = TreeNode(preorder[self.pindex])
            self.pindex += 1
            pivot = inlookup[n.val]
            n.left = dfs(lo, pivot-1)
            n.right = dfs(pivot+1, hi)

            return n
        root = dfs(l, r)
        return root