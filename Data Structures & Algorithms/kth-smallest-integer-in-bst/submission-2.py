# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        #recursive
        cnt = k
        res = None

        def dfs(node):
            nonlocal cnt, res
            if not node or cnt == 0:
                return

            dfs(node.left)
            cnt -= 1
            if cnt == 0:
                res = node.val
                return 

            dfs(node.right)

        dfs(root)
        return res
                
        