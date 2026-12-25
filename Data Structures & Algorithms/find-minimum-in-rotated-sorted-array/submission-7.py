class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 3,4,5,6,1,2
        # 3,4,5,6
        # 1,2
        # l,r = 0,len(nums) - 1 and m = (1 + r) // 2
        # if nums[m] < nums[r] search left else search right
        # search left means r = m, search right means l = m + 1

        l,r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        return nums[l]

        
        