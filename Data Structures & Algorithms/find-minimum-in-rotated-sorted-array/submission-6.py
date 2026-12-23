class Solution:
    def findMin(self, nums: List[int]) -> int:
        # define L,R,M pointers
        # If nums[M] < nums[R] then R = M
        # else L = M + 1

        res = 0
        l,r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        return nums[l]
        