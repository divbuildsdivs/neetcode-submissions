class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        N =len(nums)
        def backtrack(curr, index):
            res.append(curr)

            for i in range(index, N):
                if i != index and nums[i] == nums[i-1]:
                    continue
                curr.append(nums[i])
                backtrack(curr.copy(), i + 1)
                curr.pop()
        backtrack([], 0)

        return res
        