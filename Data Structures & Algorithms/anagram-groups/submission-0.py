class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arr = []
        ss = set()
        for i in range(len(strs)):
            a = "".join(sorted(strs[i]))
            ai = []
            if strs[i] in ss:
                continue
            for j in range(i, len(strs)):
                b = "".join(sorted(strs[j]))
                if b==a:
                    ai.append(strs[j])
                    ss.add(strs[j])
            arr.append(ai)
        return arr

        