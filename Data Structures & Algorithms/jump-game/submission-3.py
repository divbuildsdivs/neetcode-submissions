class Solution:
    def canJump(self, nums: List[int]) -> bool:
        N = len(nums)
        # memoizing index which would not lead to result
        visited = set() 

        def maxJump(index):
            if index in visited or index >= N:
                return False
            elif index == N - 1:
                return True
            num = nums[index]
            
            while num > 0 :
                if maxJump(index + num):
                    return True
                else:
                    num -= 1
        
            if num == 0:
                visited.add(index)
                return False
        return maxJump(0)
        