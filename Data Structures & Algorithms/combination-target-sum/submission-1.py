class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans= []
        curr = []
        def sol (ind, tar):
            if (tar == 0):
                ans.append(curr.copy())
                return
            if tar < 0 or ind == len(candidates):
                return
            curr.append(candidates[ind])
            sol(ind,tar-candidates[ind])
            curr.pop()
            sol(ind+1, tar)
        sol(0,target)
        return ans