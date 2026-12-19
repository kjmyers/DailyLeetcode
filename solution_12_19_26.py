class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        strings = set()
        cur = ""
        for word in words:
            cur += word
            strings.add(cur)
        if s in strings:
            return True
        else:
            return False
