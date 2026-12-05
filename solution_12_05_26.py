class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        n = len(s)
        for l in s:
            if (
                stack 
                and (abs(ord(l) - ord(stack[-1])) == 1 
                or abs(ord(l) - ord(stack[-1])) == 25)
            ):
                stack.pop()
            else:
                stack.append(l)
        
        return "".join(stack)
