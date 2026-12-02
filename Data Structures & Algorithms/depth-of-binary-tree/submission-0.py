# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
            def traverse(node) -> None:   

                if not node:
                    return 0
                        
                left = traverse(node.left)
                right = traverse(node.right)

                return max(left , right)+1

            if not root:
                return 0
            output = traverse(root)    
                
            return output 