class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups_dict = {}

        for word in strs:
            key = ''.join(sorted(word))
            if key in groups_dict:
                groups_dict[key].append(word)
            else:
                groups_dict[key] = [word]
        
        return list(groups_dict.values())
        