class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in bulbs:
            d[i]=d.get(i,0)+1
        res=[]
        for i,j in d.items():
            if j%2!=0:
                res.append(i)
        res.sort()
        return res