from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counting = Counter(nums)
        return [n for n,_ in counting.most_common(k)]