# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        stack = [[root, 1]]
        max_d = 0
        while stack:
            s, d = stack.pop()
            if s:
                max_d = max(max_d, d)
                stack.append([s.left, d + 1])
                stack.append([s.right, d + 1])

        return max_d