# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        s = []
        def dfs(curr):
            if not curr:
                return
            if curr.val >= low and curr.val <= high:
                s.append(curr.val)
            dfs(curr.right)
            dfs(curr.left)
        
        dfs(root)
        return sum(s)
