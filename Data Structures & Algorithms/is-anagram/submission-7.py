class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # algo ->
        # dict store letter and appearance count
        # lets compare w a count
        # 1 if the letter exists as in the letter is there +1 in first loop
        # then -1 in the second loop, so if the lteer is marked 0 it exists in both dicts
        if len(s) != len(t):
            return False
        letters_dict = {}
        for letter in s:
            if letter in letters_dict:
                letters_dict[letter]+=1
            else:
                letters_dict[letter] = 1
        
        for letter in t:
            if letter not in letters_dict:
                return False
            if letter in letters_dict:
                letters_dict[letter]-=1
                if letters_dict[letter] < 0:
                    return False
            
            
        return True
    


        