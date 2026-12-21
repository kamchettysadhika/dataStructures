class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy now sell future # buy less and sell more 
        # if you buy at 10 you wil have to find a value
        # greater than 10 if not you will report 0 
        # after you see a 10 if you see a value <10 mov ethe pointer there because you would ratherbuy for less cost 
        # reapt teh aboe 
        # and max teh difference because you cna only traverse in teh front 
        buy = 0 
        res = 0 
        for sell,value in enumerate(prices):
            if prices[buy]>prices[sell]:
                buy = sell 
            else:
                res = max(res,prices[sell]-prices[buy])
        return res
            

