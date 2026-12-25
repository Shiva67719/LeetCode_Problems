class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        d={}
        for i in deck:
            d[i]=d.get(i,0)+1
        g=0
        for i in d.values():
            g=gcd(g,i)
        return g>=2