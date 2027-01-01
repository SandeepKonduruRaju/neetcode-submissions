class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit,buy = 0,float('inf')
        for num in prices:
            buy = min(buy,num)
            maxprofit = max(maxprofit,num-buy)
        return maxprofit