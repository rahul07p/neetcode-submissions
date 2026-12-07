class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        hastset = set()

        for i in range(len(nums)):
            if i > k:
                hastset.remove(nums[i-k-1])
            

            if nums[i] in hastset:
                return True
            
            hastset.add(nums[i])
        return False