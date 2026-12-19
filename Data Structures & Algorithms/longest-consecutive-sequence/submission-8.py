class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_length = 0

        for i,n in enumerate(num_set):
            cur_length = 1
            cur_value = n
            if n - 1 not in num_set:
                while cur_value + 1 in num_set:
                    cur_length += 1
                    cur_value += 1
                max_length = max(max_length, cur_length)
        
        return max_length

        