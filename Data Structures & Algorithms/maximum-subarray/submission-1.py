class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxTotal = nums[0]
        total = 0
        for num in nums:
            total += num
            maxTotal = max(maxTotal, total)
            if total < 0:
                total = 0
                
        return maxTotal
        