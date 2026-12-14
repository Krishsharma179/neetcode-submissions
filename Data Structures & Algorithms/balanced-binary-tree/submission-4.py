# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def balance(node , state):

            if not node:
                return 0 , True 


            left , left_ok = balance(node.left , state)
            right , right_ok = balance(node.right , state)

            if abs(left - right) <= 1 and left_ok and right_ok:

                return max(left , right)+1 , True
            else:

                return max(left , right)+1 , False  


        output , _ = balance(root , True)

        return _      







              

        