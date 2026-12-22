class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d= {}
        for item in strs:
            a = "".join(sorted(item))
            if a in d:
                d[a].append(item)
            else:
                d[a] = [item]

        return list(d.values())            

        