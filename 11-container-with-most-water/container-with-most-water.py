class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        m=0
        while l<r:
            w=r-l
            h=min(height[l],height[r])
            area=w*h
            if m<area:
                m=area
            if height[r]>height[l]:
                l+=1
            else:
                r-=1
        return m