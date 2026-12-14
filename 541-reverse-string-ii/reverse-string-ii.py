class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        n=list(s)
        for i in range(0,len(n),k*2):
            n[i:i + k] = n[i:i + k][::-1]
        return "".join(n)

