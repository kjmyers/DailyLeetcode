class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        ret = -1 if n % 2 == 0 else n//2

        for i in range(n//2):
            if s[i] == s[n - i - 1]:
                return i
        
        return ret
