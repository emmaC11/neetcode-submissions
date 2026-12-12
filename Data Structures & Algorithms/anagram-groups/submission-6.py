class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        word_keys = {}
        # key: word

        for word in strs:
            key = ''.join(sorted(word))
            if key in word_keys:
                word_keys[key].append(word)
            else:
                word_keys[key] = [word]
        
        return list(word_keys.values())
            
        