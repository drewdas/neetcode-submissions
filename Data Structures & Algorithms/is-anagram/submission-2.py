class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_count = {}
        for i in s:
            if i in char_count:
                char_count[i] += 1
            else:
                char_count[i] = 1
        
        for n in t:
            if n in char_count:
                if char_count[n] == 1:
                    del char_count[n]
                else:
                    char_count[n] -= 1
            else:
                char_count[n] = 1
        
        return char_count == {}