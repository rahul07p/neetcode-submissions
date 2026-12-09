class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def removechar(char):
            stack = []

            for i in range(len(char)):
                if char[i] != '#':
                    stack.append(char[i])
                elif char[i] == '#' and stack:
                    stack.pop()
            return stack
        return removechar(s) ==removechar(t)
