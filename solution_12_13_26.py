class Solution:
    def shift(self, c: str, x: int):
        return chr(ord(c) + x)
    
    def replaceDigits(self, s: str) -> str:
        ret = [c for c in s]
        for i in range(1,len(ret), 2):
            ret[i] = self.shift(ret[i-1],int(ret[i]))
        
        return "".join(ret)
