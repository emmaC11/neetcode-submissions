class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # loop through each element in array
        # check first element against existing elements
        # then if no match, move to next one
        # brute force solution

        for x in range(len(nums)):
            for y in range(x+1, len(nums)):
                if nums[x] + nums[y] == target:
                    return list([x,y])

        