class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        nums.sort()
        m = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                m += 1
            else:
                if m != 1:
                    return nums[i-1]
                else:
                    m = 0
        return nums[-1]

        