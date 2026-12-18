from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Start filling nums1 from the end
        # Strategy is to compare elements from the end of both arrays
        # Case nums1 is longer, then no need to copy to nums1
        # Case nums2 is shorter, we need to copy elements to nums1
        i = m - 1 # index for source nums1
        j = n - 1 # index for source nums2
        k = m + n - 1 # index for merged array
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
        # Time complexity: O(m + n)
        # Space complexity: O(1) since we are modifying nums1 in place
