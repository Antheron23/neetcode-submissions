class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = {}
        for w in strs:
            key = "".join(sorted(w))
            if key not in grp:
                grp[key] = []
            grp[key].append(w)

        return list(grp.values())