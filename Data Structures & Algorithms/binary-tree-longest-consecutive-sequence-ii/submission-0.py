# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def longestConsecutive(self, root: Optional[TreeNode]) -> int:
    
        res = 0
        m = {}

        def get_path(root):
            nonlocal res
            if root==None:
                return 0
            inc, dec = 1, 1
            
            
            if root.left:
                linc, ldec = get_path( root.left)
                if root.left.val==root.val+1:
                    inc = max(inc, 1+linc)
                elif root.left.val==root.val-1:
                    dec = max(inc, 1+ldec)
                
                
            if root.right:
                rinc, rdec = get_path( root.right)
                if root.right.val==root.val+1:
                    inc = max(inc, 1+rinc)
                elif root.right.val==root.val-1:
                    dec = max(inc, 1+rdec)
                
            
            res = max(res, inc+dec)
            return inc, dec
        get_path(root)
        return res-1