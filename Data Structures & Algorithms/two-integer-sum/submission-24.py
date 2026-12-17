class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp_map = {}

        for i,n in enumerate(nums):
            complement = target - n
            if complement in comp_map:
                return [comp_map[complement], i]
            comp_map[n] = i
        
        return []
        