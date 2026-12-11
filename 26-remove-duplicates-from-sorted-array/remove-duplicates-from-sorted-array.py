class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0

        write_idx = 0

        for read_idx in range(1, len(nums)):
            if nums[read_idx] != nums[write_idx]:
                write_idx += 1
                nums[write_idx] = nums[read_idx]

        return write_idx + 1


if __name__ == "__main__":
    sol = Solution()

    nums1 = [1, 1, 2]
    k1 = sol.removeDuplicates(nums1)
    print("k =", k1, "| unique prefix:", nums1[:k1])  
  
    nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k2 = sol.removeDuplicates(nums2)
    print("k =", k2, "| unique prefix:", nums2[:k2])  