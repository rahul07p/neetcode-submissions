class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        mid , lo , high =  0 ,0 , len(nums)-1

        while mid <= high:
            c = nums[mid]
            if c == 0:
                nums[mid] , nums[lo] = nums[lo],nums[mid]
                mid += 1
                lo +=1
            elif c == 1:
                mid +=1
            else:
                nums[mid] , nums[high] = nums[high],nums[mid]
                high -=1