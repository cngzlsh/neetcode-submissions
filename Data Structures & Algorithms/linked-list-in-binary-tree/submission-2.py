import sys

class Solution:
    def isSubPath(self, head: Optional[ListNode], root: Optional[TreeNode]) -> bool:
        sys.setrecursionlimit(10000)
        orig_head = head

        def dfs(node, curr, found):
            if curr is None:
                return True
            if not node:
                return False
            
            if not found:
                if node.val == curr.val:
                    return (
                        dfs(node.left, curr.next, True)
                        or dfs(node.right, curr.next, True)
                        or dfs(node.left, orig_head, False)
                        or dfs(node.right, orig_head, False)
                    )
                else:
                    return dfs(node.left, orig_head, False) or dfs(node.right, orig_head, False)
            else:
                if node.val == curr.val:
                    return dfs(node.left, curr.next, True) or dfs(node.right, curr.next, True)
                else:
                    return False
        
        return dfs(root, head, False)