class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        self.result = []
        self.state = []
        
        def dfs(i):

            if len(nums)<=i:
                self.result.append(self.state.copy())
                
                return
                

            self.state.append(nums[i]) 
            dfs(i+1)

            self.state.pop()
            dfs(i+1)   
        
        dfs(0)

        return self.result 