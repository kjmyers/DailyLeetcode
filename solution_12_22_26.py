class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        n = sorted(c.values(), reverse=True)

        ret = 0
        while len(n) > k:
            ret += n.pop()
        
        return ret
