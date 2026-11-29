class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hastset = {}

        for i , num in enumerate(nums):
            digit = target - num
            if digit in hastset:
                return [hastset[digit],i]
            hastset[num] = i
        