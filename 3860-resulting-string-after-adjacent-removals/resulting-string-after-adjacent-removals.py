class Solution:
    def resultingString(self, s: str) -> str:
        l=[]
        for i in s:
            if l:
                t = abs(ord(l[-1]) - ord(i))
                if t==1 or t==25:
                    l.pop()
                    continue
            l.append(i)
        return "".join(l)