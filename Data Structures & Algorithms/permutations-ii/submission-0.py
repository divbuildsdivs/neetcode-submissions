
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = set()
        n = len(nums)
        nums.sort()
        
        def backtrack(arr, indexused):
            nonlocal n, res
            if len(arr) == n:
                res.add(tuple(arr))
            for i in range(n):
                if i in indexused:
                    continue
                arr.append(nums[i])
                indexused.add(i)
                backtrack(arr, indexused)
                arr.pop()
                indexused.remove(i)
        backtrack([], set())
        listres = [list(arr) for arr in res]
        return listres