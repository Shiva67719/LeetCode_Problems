class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # ans=[]
        # for i in range(0,(n)):
        #     ans.append(nums[i])
        #     ans.append(nums[n+i])
        # return ans
        ans=[0]*(2*n)
        for i in range(n):
            ans[2*i] = nums[i]# this is for even position
        for i in range(n):
            ans[2*i+1]=nums[n+i]# this is for odd position
        return ans