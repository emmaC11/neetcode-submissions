class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # empty dict of word groups
        groups = {}
        for word in strs:
            # split word into sorted list
           key = "".join(sorted(word))
           if key in groups:
            groups[key].append(word)
           else:
            groups[key] = [word]
        return list(groups.values())
        