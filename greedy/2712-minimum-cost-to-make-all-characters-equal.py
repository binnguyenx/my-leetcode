class Solution:
    def minimumCost(self, s: str) -> int:
        n = len(s)
        total = 0
        i = 1
        while i <= n - 1:
            if s[i] != s[i - 1]:
                # the things we need to focus is += cost(i)
                # reason for that is we take the previous index inclusively
                total += min(i, n - i)
            i += 1
        return total

        # Time: O(n)
        # Space: O(1)
