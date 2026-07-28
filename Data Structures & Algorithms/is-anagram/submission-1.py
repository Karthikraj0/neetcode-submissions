class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        word_dict = {}
        for i in s:
            if i not in word_dict:
                word_dict[i]=1
            else:
                word_dict[i]+=1
        for i in t:
            if i not in word_dict:
                return False
            word_dict[i]-=1
            if word_dict[i]<0:
                return False
        return True    