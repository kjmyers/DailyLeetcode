class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        
        if len(nums) < 2:
            return 0
        leftsum = nums[0]
        rightsum = sum(nums[1:])
        
        leftCount = 1
        rightCount = len(nums)-1
        
        cur = abs(leftsum - rightsum//rightCount)
        ret = 0
        
        for i in range(1,len(nums)):
            leftsum += nums[i]
            leftCount += 1
            
            rightsum -= nums[i]
            rightCount -= 1
            
            if rightsum == 0:
                rightCount = 1
            
            #print(rightsum, rightCount)
            
            totalSum = abs(leftsum//leftCount - rightsum//rightCount)
            
            #print(totalSum)
                        
            if totalSum < cur:
                ret = i
                cur = totalSum
        
        return ret
