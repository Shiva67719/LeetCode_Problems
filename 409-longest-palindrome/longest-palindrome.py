class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        res=0
        odd=False
        for j in d.values():
            if j%2==0:
                res+=j
            else:
                res+=j-1
                odd=True
        if odd:
            res+=1
        return res