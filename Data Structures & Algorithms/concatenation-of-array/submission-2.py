class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0]*(2*n)
        for x in range(2*n):
            ans[x] = nums[x%n]
        return ans

        