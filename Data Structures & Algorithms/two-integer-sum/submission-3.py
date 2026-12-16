class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for i in range(len(nums)):
            n = target - nums[i]

            if n in hm:
                return [hm[n], i]
            hm[nums[i]] = i
            