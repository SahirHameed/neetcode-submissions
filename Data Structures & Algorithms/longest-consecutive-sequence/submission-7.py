class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxLength = 0
        nums_set = set(nums)

        for n in nums_set:
            if n - 1 not in nums_set:
                currLength = 1
                while n + currLength in nums_set:
                    currLength += 1
                maxLength = max(maxLength, currLength)
        
        return maxLength