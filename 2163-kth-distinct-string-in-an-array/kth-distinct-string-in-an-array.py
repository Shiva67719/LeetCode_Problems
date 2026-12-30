class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        c=0
        for i,j in d.items():
            if j==1:
                c+=1
            if c==k:
                return i
        return ""