# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        if self.isSameTree(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ps = deque([p])
        qs = deque([q])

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