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

        prefix = [1] * len(nums)
        postfix = [1] * len(nums)
        result = [1] * len(nums)
        
        for i in range(1, len(nums)):
          prefix[i] = prefix[i - 1] * nums[i -1]
        
        for i in range(len(nums) - 2, -1, -1):
          postfix[i] = postfix[i + 1] * nums[i + 1]
        
        for i in range(len(nums)):
          result[i] = prefix[i] * postfix[i]

        
        return result      

