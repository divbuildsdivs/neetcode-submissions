class Solution:
    def jump(self, nums: List[int]) -> int:
        visited = set()
        N = len(nums)
        jumpCountMin = N
        def maxJump(index, jumpCount):
            nonlocal jumpCountMin
            if index in visited or index >= N:
                return
            elif index == N - 1:
                jumpCountMin = min(jumpCountMin, jumpCount)
                return
            num = nums[index]
            
            while num > 0 :
                maxJump(index + num, jumpCount + 1)
                num -= 1
        
            if num == 0:
                visited.add(index)
                return
        maxJump(0, 0)
        return jumpCountMin
        