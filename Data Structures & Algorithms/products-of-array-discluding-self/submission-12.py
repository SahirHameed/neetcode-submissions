class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Res = [1] * len(nums)
        # Nested for loop, i,j. If i != j, res[i] *= nums[j]
        # Return res

        # res = [1] * len(nums)
        # for i in range(len(nums)):
        #     for j in range(len(nums)):
        #         if i != j:
        #             res[i] *= nums[j]
        
        # return res

        res = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res

