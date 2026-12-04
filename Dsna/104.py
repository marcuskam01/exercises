# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        #if root is the empty it has no height
        if root is None:
            return 0

        #check left and right recursively
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        #if left/right exists then the heigh is the max of either plus the root itself
        max_depth = 1+max(left,right)

        return max_depth