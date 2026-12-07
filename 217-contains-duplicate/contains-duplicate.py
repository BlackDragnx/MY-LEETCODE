class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen: Set[int] = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
 
        return False

if __name__ == "__main__":
    sol = Solution()

    nums1 = [1, 2, 3, 1]
    print("Input:", nums1)
    print("Output:", sol.containsDuplicate(nums1))  

    nums2 = [1, 2, 3, 4]
    print("Input:", nums2)
    print("Output:", sol.containsDuplicate(nums2)) 