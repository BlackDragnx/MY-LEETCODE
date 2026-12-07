class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        result: List[int] = []

        for i in range(n):
            result.append(nums[i])
            result.append(nums[i + n])
        return result


if __name__ == "__main__":
    sol = Solution()

    nums1 = [2, 5, 1, 3, 4, 7]
    n1 = 3
    print("Input:", nums1, "n =", n1)
    print("Output:", sol.shuffle(nums1, n1)) 

    nums2 = [1, 2, 3, 4, 4, 3, 2, 1]
    n2 = 4
    print("Input:", nums2, "n =", n2)
    print("Output:", sol.shuffle(nums2, n2))  
        