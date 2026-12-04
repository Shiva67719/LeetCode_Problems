class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # if s[1]==s[-2]:
        #     return 1
        # else:
        #     return -1

        
        n=len(s)
        for i in range(n):
            if s[i]==s[n-i-1]:
                return i
        return -1