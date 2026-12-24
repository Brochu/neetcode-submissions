# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> [int, int]:
        def dfs(c: TreeNode) -> int:
            if c is None:
                return (0, -1001)
            
            [l_out, l_in] = dfs(c.left);
            l_out = max(l_out, 0)
            [r_out, r_in] = dfs(c.right);
            r_out = max(r_out, 0)

            out_sum = max(c.val, c.val + l_out, c.val + r_out)
            in_sum = max(c.val, c.val + l_out + r_out, l_in, r_in)

            return (out_sum, in_sum)
        
        [max_in, max_out] = dfs(root)
        return max(max_in, max_out)