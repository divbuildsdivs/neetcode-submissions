class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        all_nums = [i for i in range(1, n+1)]
        # xorr_1 = 0
        # xorr_2 = nums[0]
        # for i in range(0, n):
        #     xorr_1 = xorr_1 ^ all_nums[i]
        # for i in range(1, n):
        #     xorr_2 = xorr_2 ^ nums[i]
        # return xorr_1 ^ xorr_2
        sum_1 = sum(all_nums)
        sum_2 = sum(nums)
        
        return sum_1 - sum_2



        