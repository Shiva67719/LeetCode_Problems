class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_total=0
        for i in range(len(accounts)):
            total=sum(accounts[i])
            max_total=max(max_total,total)
        return max_total