class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = collections.Counter(nums)
        freq = [[] for _ in range(len(nums)+1)]
        for num, times in hm.items():
            freq[times].append(num)

        ans = []

        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                ans.append(n)

                if len(ans) == k:
                    return ans
        return []
            
