class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_dict = {}
        if len(s) != len(t):
            return False
        for i in s:
            if i not in word_dict:
                word_dict[i] = 1
            else:
                word_dict[i] += 1
        for i in t:
            if i not in word_dict :
                return False
            elif word_dict[i] == 1:
                word_dict[i] -= 1
                word_dict.pop(i)
            else:
                word_dict[i] -= 1

        return True
            
        