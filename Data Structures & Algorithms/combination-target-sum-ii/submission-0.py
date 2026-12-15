class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        curr = []
        candidates.sort()
        def sol(ind, tar):
            if tar == 0:
                ans.append(curr.copy())
                return
            if tar < 0:
                return
            for i in range(ind, len(candidates)):
                if i > ind and candidates[i] == candidates[i - 1]:
                    continue
                curr.append(candidates[i])
                sol(i + 1, tar - candidates[i])
                curr.pop()
        sol(0, target)
        return ans