class Solution:
    def reverseWords(self, s: str) -> str:
       rev=s.split()
       rev_words=rev[::-1]
       rev_string=" ".join(rev_words)
       return rev_string