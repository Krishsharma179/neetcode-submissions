class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1
        mid = 0

        while L <= R:

            mid = (L + R) // 2

            if target <= nums[-1]:

                if nums[mid] == target:
                    return mid

                elif nums[mid] <= nums[-1]:
                    if nums[mid] < target:
                        L = mid + 1
                    else:
                        R = mid - 1

                else:
                    L = mid + 1

            else:

                if nums[mid] == target:
                    return mid

                elif nums[mid] >= nums[0]:
                    if nums[mid] < target:
                        L = mid + 1
                    else:
                        R = mid - 1

                else:
                    R = mid - 1

        return -1
            







        