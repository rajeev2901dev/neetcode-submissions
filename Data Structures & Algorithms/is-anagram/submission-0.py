class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s)!=len(t):
        return False
      else:
        str1=list(s)
        str2=list(t)
        str1=sorted(str1)
        str2=sorted(str2)
        for i in range(len(s)):
            if str1[i]!=str2[i]:
                return False
        return True
        