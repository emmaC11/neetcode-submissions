class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # dict, store letter and count of appearance should
        # compare against 0, if is less or equal 0 is an anagram

        if len(s) != len(t):
            return False
        chars = {}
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
            
             
            
            
            

        


        
        
        
        