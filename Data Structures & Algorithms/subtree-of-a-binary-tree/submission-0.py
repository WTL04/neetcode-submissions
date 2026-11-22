# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        
        def dfs(r, s):
            # empty nodes at the same time, equals same structure
            if not r and not s:
                return True

            # search tree vs subtree to see if they match
            if r and s and r.val == s.val:
                return dfs(r.left, s.left) and dfs(r.right, s.right)

            # false othervwise
            return False

        if not root:
            return False
        if not subRoot:
            return True

        if dfs(root, subRoot):
            return True

        # continue searching tree with subRoot until root.val == subroot.val
        return (self.isSubtree(root.left, subRoot) or
               self.isSubtree(root.right, subRoot))