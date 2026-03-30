from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_numbers = set()
        for x in nums:
            if x in seen_numbers:
                return True
            seen_numbers.add(x)
        return False


nums = [1, 2, 3, 3]

sol = Solution()
print(sol.hasDuplicate(nums))