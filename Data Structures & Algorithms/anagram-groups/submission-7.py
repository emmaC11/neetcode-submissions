class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # want to find a unique key
        # which is the word sorted
        # when sorted anagram are all the same
        # if matches key add to that key
        # else other entry

        keys_dict = {}

        for word in strs:
            key = ''.join(sorted(word))
            if key in keys_dict:
                keys_dict[key].append(word)
            else:
                keys_dict[key] = [word]
        
        return list(keys_dict.values())
        