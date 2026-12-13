from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        # print(nums)

        # sorted returns new list 
        return(sorted(counts, key=counts.get, reverse=True))[:k]
        