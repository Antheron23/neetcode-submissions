class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        ans = []
        current = []

        def solve(index, target):

            # Found a valid combination
            if target == 0:
                ans.append(current.copy())
                return

            # Invalid path
            if target < 0 or index == len(candidates):
                return

            # Take the current number
            current.append(candidates[index])
            solve(index, target - candidates[index])

            # Backtrack
            current.pop()

            # Skip the current number
            solve(index + 1, target)

        solve(0, target)
        return ans