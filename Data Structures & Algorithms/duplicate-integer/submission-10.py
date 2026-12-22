class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_check = set()

        for num in nums:
            if num in num_check:
                return True
            else:
                num_check.add(num)
        
        return False
        