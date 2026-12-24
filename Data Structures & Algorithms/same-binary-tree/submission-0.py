# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ps = deque()
        ps.append(p)

        qs = deque()
        qs.append(q)

        while ps and qs:
            tp = ps.popleft()
            tq = qs.popleft()
            if tp is None and tq is None:
                continue

            if tp is None or tq is None or tp.val != tq.val:
                return False

            ps.append(tp.left)
            ps.append(tp.right)
            qs.append(tq.left)
            qs.append(tq.right)

        return ps == qs