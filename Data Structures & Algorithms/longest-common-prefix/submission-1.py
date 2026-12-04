class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ref=strs[0]
        n=len(ref)
        for i in strs:
           if len(i)<n:
             n=len(i)
        
        for j in range(n):
            for i in strs:
                if ref[j]!=i[j]:
                    return ref[:j]
        return ref[:n]
                    