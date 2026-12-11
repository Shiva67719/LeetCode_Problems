class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # d={}
        # c=0
        # num=nums1+nums2
        # for i in range(len(num)):
        #     d[i]=d.get(i,0)+1
        #     if d[i]>1:
        #         c+=1
        # return c
        # num=list(set(nums1)&(nums2))
        # return num
        return list(set(nums1) & set(nums2))