class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starters = []
        nums = set(nums)
        maxl = 0

        for n in nums:
            if n-1 not in nums:
                starters.append(n)
        
        for s in starters:
            curr = s
            l=1
            while curr+1 in nums:
                l += 1
                curr = curr+1
            maxl = max(maxl, l)
        return maxl