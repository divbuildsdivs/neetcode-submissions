class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        xor_sum = 0
        N = len(nums)
        def backtrack(curr_xor, index):
            nonlocal xor_sum
            xor_sum += curr_xor

            for i in range(index, N):
                backtrack(curr_xor ^ nums[i], i + 1)
        
        backtrack(0, 0)
        return xor_sum

