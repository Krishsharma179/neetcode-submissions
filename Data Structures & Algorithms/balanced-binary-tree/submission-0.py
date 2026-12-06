# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def balance(node):

            if not node:
                return (-1 , True)

            left , l_ok = balance(node.left)
            right , r_ok= balance(node.right) 

            if abs(left - right) <= 1 and l_ok and r_ok:
                return (max(left , right) + 1 , True)
            else:
                return (max(left , right) + 1 , False)


        output , _ = balance(root)             

        return _

        