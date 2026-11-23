class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}

        for word in strs:
            key = " ".join(sorted(word))
            if key not in group:
                group[key] = []

            group[key].append(word)
        result = list(group.values())

        return result