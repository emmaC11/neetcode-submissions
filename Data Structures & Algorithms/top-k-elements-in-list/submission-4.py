from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create dict with the elements and its frequencies
        # can leverage the python Counter method
        # then we want to sort in descending order (high - lowest)
        # and slice the string based on the 'k' number of element

        nums_dict = Counter(nums)

        return sorted(nums_dict, key=nums_dict.get, reverse=True)[:k]


        