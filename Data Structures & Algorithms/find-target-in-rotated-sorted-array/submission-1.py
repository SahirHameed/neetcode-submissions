class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # binary search left, mid, right pointers
        # 2 sorted portions of the list
            # Case A: left side sorted and target is here
                # target <= nums[mid] or nums[left] <= target
            # Case B: left side sorted but no target
                # target > nums[mid] or target < nums[left]
            # Case C: right side sorted and target is here
                # target >= nums[mid] or target <= nums[right]
            # Case D: right side sorted but no target
                # target < nums[mid] or target > nums[right]
        
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            
            if nums[left] <= nums[mid]:
                # Left half is sorted

                if target >= nums[left] and target < nums[mid]:
                    # Search left
                    right = mid - 1
                else:
                    # Search right
                    left = mid + 1
            else:
                # Right half is sorted

                if target > nums[mid] and target <= nums[right]:
                    # Search right
                    left = mid + 1
                else:
                    # Search left
                    right = mid - 1
        
        return -1

