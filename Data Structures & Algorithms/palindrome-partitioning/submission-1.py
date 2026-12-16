class Solution:
    def partition(self, s):
        res = []
        curr = []

        def ispali(s, i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i, j = i + 1, j - 1
            return True

        def bac(i, j):
            if j >= len(s):
                if i == j:
                    res.append(curr.copy())
                return

            if ispali(s, i, j):
                curr.append(s[i:j+1])
                bac(j + 1, j + 1)
                curr.pop()

            bac(i, j + 1)

        bac(0, 0)
        return res