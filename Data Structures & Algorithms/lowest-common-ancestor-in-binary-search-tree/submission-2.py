# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if (not q and not p) or not root:
            return None
        elif not q or p == root:
            return p
        elif not p or q == root:
            return q;

        curr = root;

        while (curr):
            p_check = curr.val >= p.val
            q_check = curr.val >= q.val

            if (p_check != q_check) or (curr == p) or (curr == q):
                break;

            if (p_check):
                curr = curr.left
            else:
                curr = curr.right

        return curr