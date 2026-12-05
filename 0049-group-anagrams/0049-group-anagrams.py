class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            key = "".join(sorted(word))  # 'eat' -> 'aet'

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())
