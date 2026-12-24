# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.walkTree(root, 0);

    def walkTree(self, root: Optional[TreeNode], depth: int) -> int:
        if not root:
            return depth
        
        return max(self.walkTree(root.left, depth+1), self.walkTree(root.right, depth+1))