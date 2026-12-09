class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        s = s1.split()
        t = s2.split()

        res = s+t

        count = Counter(res)

        ans = []
        for word in count:
            if count[word]==1:
                ans.append(word)
        return ans
