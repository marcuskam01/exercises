# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        #check every sub tree if they're similar

        #both are empty: return true
        if p is None and q is None:
            return True

        #one is empty and the other is not
        if p is None or q is None:
            return False

        #check values
        if p.val != q.val:
            return False
        
        #check recursively for left and right
        return (
        (self.isSameTree(p.left, q.left)) and
        (self.isSameTree(p.right, q.right)))