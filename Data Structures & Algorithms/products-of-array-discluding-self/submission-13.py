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

        answer = [1] * len(nums)
        
        prefix = 1
        for i in range(len(nums)):
          answer[i] *= prefix
          prefix *= nums[i]
        
        # nums = [1,2,3,4]
        # [1, 1, 8, 6]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
          answer[i] *= postfix
          postfix *= nums[i]
        
        return answer

