class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        right = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i] , nums[right] = nums[right] , nums[i]
                right += 1
        
        