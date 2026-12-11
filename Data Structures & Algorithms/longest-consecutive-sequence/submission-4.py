class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)

        len = 0

        for n in nums:
            if (n-1) not in numset:
                longest = 0
                while (longest+n) in numset:
                    longest+=1
                len = max(len,longest)
        return len
        