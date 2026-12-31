class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a=edges[0][0]
        b=edges[0][1]
        ac=0
        bc=0
        for i in edges:
            for j in i:
                if j==a:
                    ac+=1
                elif j==b:
                    bc+=1
        if ac==len(edges):
            return a
        return b