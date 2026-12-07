class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # what do all anagrams have in common?
        # unique key - sorted alphabetically
        # loop through list and check if it is alreaady in the dict
        # if yes, it is an anagram
        # each unique added to the dict

        key_dict = {}

        for word in strs:
            key = ''.join(sorted(word))
            if key in key_dict:
                key_dict[key].append(word)
            else:
                key_dict[key] = [word]

        return list(key_dict.values())
        