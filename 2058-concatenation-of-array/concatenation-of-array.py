from typing import List


class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums


if __name__ == "__main__":
    sol = Solution()

    
    nums1 = [1, 2, 1]
    print("Input:", nums1)
    print("Output:", sol.getConcatenation(nums1))  # [1, 2, 1, 1, 2, 1]

    
    nums2 = [1, 3, 2, 1]
    print("Input:", nums2)
    print("Output:", sol.getConcatenation(nums2))  # [1, 3, 2, 1, 1, 3, 2, 1]