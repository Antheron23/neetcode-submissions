class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        stack = []
        def backtracking(openi, closei):
            if openi == closei == n:
                res.append("".join(stack))
                return
            if openi < n:
                stack.append("(")
                backtracking(openi+1, closei)
                stack.pop()
            if closei < openi:
                stack.append(")")
                backtracking(openi, closei+1)
                stack.pop()
        backtracking(0,0)
        return res