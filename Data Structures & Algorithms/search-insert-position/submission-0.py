class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        N = len(nums)
        l = 0 
        r = N - 1
        mid = 0
        while l <= r:
            mid = (l + r)//2
            if nums[mid] == target:
                return mid
            if target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        
        return r + 1