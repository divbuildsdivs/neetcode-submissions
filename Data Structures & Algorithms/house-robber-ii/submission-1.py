class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp_0 = [0] * (n-1)
        dp_1 = [0] * (n)
        if n == 1:
            return nums[0]
        for i in range(n - 1):
            if i == 0:
                dp_0[i] = nums[0]
            elif i == 1:
                dp_0[i] = max(nums[0], nums[1])
            else:
                dp_0[i] = max(nums[i] + dp_0[i - 2], dp_0[i-1])
        for i in range(1, n):
            if i == 1:
                dp_1[i] = nums[1]
            elif i == 2:
                dp_1[i] = max(nums[1],nums[2])
            else:
                dp_1[i] = max(nums[i] + dp_1[i - 2], dp_1[i-1])
        
           
        return max(dp_0[n-2], dp_1[n-1])
           