# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
            
        Q = deque()
        Q.append((root, 0))

        res = []
        while Q:
            (node, idx) = Q.popleft()
            if node.left is not None:
                Q.append((node.left, idx + 1))
            if node.right is not None:
                Q.append((node.right, idx + 1))

            if len(res) > idx:
                target = res[idx]
            else:
                target = []
                res.append(target)
            
            target.append(node.val)
        return res