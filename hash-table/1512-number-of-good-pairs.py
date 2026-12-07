from collections import Counter


class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        count = 0
        seen = Counter(nums)
        for freq in seen.values():
            count += freq * (freq - 1) // 2
        return count

        # Time: O(n)
        # Space: O(k)
