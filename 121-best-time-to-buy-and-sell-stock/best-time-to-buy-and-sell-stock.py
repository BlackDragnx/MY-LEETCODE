from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit

        return max_profit


if __name__ == "__main__":
    sol = Solution()

    prices1 = [7, 1, 5, 3, 6, 4]
    print("Input:", prices1)
    print("Output:", sol.maxProfit(prices1))  

   
    prices2 = [7, 6, 4, 3, 1]
    print("Input:", prices2)
    print("Output:", sol.maxProfit(prices2)) 