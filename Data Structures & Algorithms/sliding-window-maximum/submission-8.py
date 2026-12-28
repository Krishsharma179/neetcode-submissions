from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:


        L = R = 0
        set_max = deque()
        output = []

        while R < len(nums):
            while set_max and nums[set_max[-1]] < nums[R]:
                set_max.pop()

            set_max.append(R)

            if L > set_max[0]:
                set_max.popleft()

            if (R + 1) >= k:
                output.append(nums[set_max[0]])
                L += 1
            R += 1

        return output
     
             



        