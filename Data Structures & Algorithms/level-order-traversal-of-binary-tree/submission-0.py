# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        self.output = []
        queue = collections.deque()
        queue.append(root)

        while queue:
            lenght = len(queue)
            level = [] 
            for i in range(lenght):

                node = queue.popleft()

                if node:
                    level.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)

            if level:
                self.output.append(level)

                


                

        

        return self.output 


        
        
        
        