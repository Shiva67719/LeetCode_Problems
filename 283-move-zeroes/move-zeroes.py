class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # s=0
        # for i in range(0,len(nums)):
        #     if nums[i]!=0:
        #         nums[s]=nums[i]
        #         s+=1
        # for j in range(s,len(nums)):
        #     nums[j]=
        
        l = 0

        for r in range(len(nums)):
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1