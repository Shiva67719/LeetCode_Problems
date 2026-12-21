class Solution:
    def maxProduct(self, n: int) -> int:
        # max1=0
        # max2=0
        # while n>0:
        #     res=n%10
        #     if res>max1:
        #         max2=max1
        #         max1=res
        #     elif res > max2:
        #         max2=res
        #     n=n//10
        # return max1*max2
        # res=list(map(int,str(n)))
        # max_prod=0
        # for i in range(len(res)):
        #     for j in range(i+1,len(res)):
        #         product=res[i]*res[j]
        #         if product>max_prod:
        #             max_prod=product
        # return max_prod

        res=list(map(int,str(n)))
        res.sort(reverse=True)
        return res[0]*res[1]