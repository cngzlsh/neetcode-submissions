# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        from functools import cache
        @cache
        def dfs(node, robbed):
            if not node:
                return 0
            
            # robbed last house: cannot rob this one
            if robbed:
                return dfs(node.left, False) +  dfs(node.right, False)
            else:
                # rob this one
                rob = node.val + dfs(node.left, True) + dfs(node.right, True)
                skip = dfs(node.left, False) + dfs(node.right, False)
            return max(rob, skip)
        
        return dfs(root, False)
