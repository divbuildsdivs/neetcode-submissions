class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 1
        # [1,1,2,2,3,4, ]
        # i = 1, ->[1, -200, 2, 3,..]
        # i = 2 -> [1, 2, -200, 3,...]
        # i = 3 -> [1, 2, 3, -200, 4]
        l = 1
        r = 1

        while l < len(nums) and r < len(nums):
            if nums[l] <= nums[l - 1]:
                nums[l] = nums[r]
                r += 1
            elif l == r:
                l += 1
                r += 1
            else:
                l += 1
        while i < len(nums) and nums[i] > nums [i - 1]:
                i += 1 
        
        return i

        