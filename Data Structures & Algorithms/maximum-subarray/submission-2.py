class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cs = 0
        ms = float('-inf')

        i, j = 0, 0

        while j < len(nums):
            cs += nums[j]
            ms = max(ms, cs)

            if cs < 0:
                i = j +1
                cs = 0
            j+=1
        return ms