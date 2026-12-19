# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from math import inf 

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node, maxi , mini):

            if not node:
                return True

            if not maxi > node.val > mini:
                return False     

            left = dfs(node.left , node.val , mini)
            right = dfs(node.right , maxi , node.val)

            

            return left and right  

        return dfs(root , inf , -inf)       

            
            
     
        