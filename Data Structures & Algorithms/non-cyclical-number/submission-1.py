class Solution:
    def isHappy(self, n: int) -> bool:
        def getnext(a):
            total = 0

            while a >0:
                digit  = a%10
                total += digit**2
                a //= 10

            return total
        
        slow = n
        fast = getnext(n)

        while fast != 1 and slow != fast:
            slow = getnext(slow)
            fast = getnext(getnext(fast))
        return fast == 1