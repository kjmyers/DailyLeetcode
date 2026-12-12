class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = 0
        second = 0
        for num in nums:
            if abs(num) > first:
                second = first
                first = abs(num)
            elif abs(num) > second:
                second = abs(num)
        
        return first * second * 10**5
