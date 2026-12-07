class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # dict containing letter and occur count
        # check is the letter in the dict
        # if yes += 1 else add it
        # in second loop count it should drop to 0
        # so if its greater than 0 its not an anagram

        chars = {}

        if len(s) != len(t):
            return False
    
        for letter in s:
            if letter in chars:
                chars[letter] += 1
            else:
                chars[letter] = 1
        
        for letter in t:
            if letter not in chars:
                return False
            if letter in chars:
                chars[letter] -= 1
                if chars[letter] < 0:
                    return False
        return True

        