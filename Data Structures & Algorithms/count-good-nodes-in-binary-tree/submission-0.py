# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from math import inf

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        

        self.output = 0 
        def dfs(node , maximum):

            if not node:
                return 

            if node.val >= maximum:
                self.output += 1 

            maximum = max(maximum , node.val)        

            left = dfs(node.left , maximum)
            right = dfs(node.right , maximum)

        dfs(root , -inf)

        return self.output        








