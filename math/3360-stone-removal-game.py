class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False
        k = 10
        for i in range(10):
            if n < k:
                return i % 2 == 1
            n -= k
            k -= 1
        return False

        # Time: O(10)
        # Space: O(1)
