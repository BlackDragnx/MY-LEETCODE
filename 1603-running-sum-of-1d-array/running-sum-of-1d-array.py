class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        total = 0
        result: List[int] = []

        for num in nums:
            total += num
            result.append(total)

        return result


if __name__ == "__main__":
    sol = Solution()
    sample = [1, 2, 3, 4]
    print("Input:", sample)
    print("Output:", sol.runningSum(sample)) 