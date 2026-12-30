class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        li,i,maxP=0,1,0

        while(i<len(prices)):
            p=prices[i]-prices[li]
            if(p>maxP):
                maxP=p
            if(prices[i]<prices[li]):
                li=i
            i+=1
        return maxP            