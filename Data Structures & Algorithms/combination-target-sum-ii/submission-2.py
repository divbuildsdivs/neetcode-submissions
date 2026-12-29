class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def backtrack(curr, index, total):
            if total == target:
                res.append(curr.copy())
                return
            else:
                for i in range(index, len(candidates)):
                    if i != index and candidates[i] == candidates[i-1]:
                        continue
                    
                    if total + candidates[i] > target:
                        break
                    curr.append(candidates[i])
                    backtrack(curr, i + 1, total + candidates[i])
                    curr.pop()
        backtrack([], 0, 0)
        return res

        