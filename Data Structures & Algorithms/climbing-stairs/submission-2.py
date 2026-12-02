class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n
        
        prev = 2
        next = 3
        curr =0

        for _ in range(3,n):
            curr = next+prev
            prev = next
            next = curr
        return curr