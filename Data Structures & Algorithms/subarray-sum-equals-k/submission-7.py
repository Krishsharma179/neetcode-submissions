class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # silding window does not like work in the arbitary      negative number 

        count = 0
        curr_count = 0
        prefix = {0 : 1}

        for i in nums:
            curr_count += i
            comp = curr_count - k

            if comp in prefix:
                count += prefix[comp]
             
            prefix[curr_count] = prefix.get(curr_count, 0) + 1              


        return count       



                  

 
        