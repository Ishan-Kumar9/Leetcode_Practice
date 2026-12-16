class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = []
        dictt = {}
        for i in strs:
            key = tuple(sorted(i))

            if key not in dictt:
                dictt[key] = []

            dictt[key].append(i)

        for i in dictt:
            res.append(dictt[i])

        return res
            