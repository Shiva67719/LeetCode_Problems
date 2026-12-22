class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=Counter(s)
        if len(count)<=k:
            return 0
        value=sorted(count.values())
        remove=len(count)-k
        return sum(value[:remove])

        