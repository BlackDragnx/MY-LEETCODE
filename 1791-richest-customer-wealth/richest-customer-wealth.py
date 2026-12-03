class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        max_wealth = 0

        for account in accounts:
            wealth = sum(account)
            if wealth > max_wealth:
                max_wealth = wealth

        return max_wealth


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    accounts1 = [[1, 2, 3], [3, 2, 1]]
    print("Input:", accounts1)
    print("Output:", sol.maximumWealth(accounts1)) 

  
    accounts2 = [[1, 5], [7, 3], [3, 5]]
    print("Input:", accounts2)
    print("Output:", sol.maximumWealth(accounts2)) 