# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        res = []
        while q:
            len_q = len(q)
            right_view = None
            for _ in range(len_q):
                node = q.popleft()
                if node:
                    right_view = node
                    q.append(node.left)
                    q.append(node.right)
            if right_view:
                res.append(right_view.val)
        return res
        