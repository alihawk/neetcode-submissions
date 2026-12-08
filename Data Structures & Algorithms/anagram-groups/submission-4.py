from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lookup = defaultdict(list)


        for key in strs:
            word = "".join(sorted(key))
            lookup[word].append(key)

        return list(lookup.values())