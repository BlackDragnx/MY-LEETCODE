class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        p1 = m - 1
        p2 = n - 1
        write_idx = m + n - 1

        while p2 >= 0:
            if p1 >= 0 and nums1[p1] > nums2[p2]:
                nums1[write_idx] = nums1[p1]
                p1 -= 1
            else:
                nums1[write_idx] = nums2[p2]
                p2 -= 1
            write_idx -= 1


if __name__ == "__main__":
    sol = Solution()

    nums1_a = [1, 2, 3, 0, 0, 0]
    nums2_a = [2, 5, 6]
    sol.merge(nums1_a, 3, nums2_a, 3)
    print("Merged 1:", nums1_a) 

    nums1_b = [1]
    nums2_b: List[int] = []
    sol.merge(nums1_b, 1, nums2_b, 0)
    print("Merged 2:", nums1_b)  