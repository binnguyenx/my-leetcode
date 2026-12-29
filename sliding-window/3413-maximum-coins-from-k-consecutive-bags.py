class Solution:
    def maximumCoins(self, coins: list[list[int]], k: int) -> int:
        coins.sort(key=lambda x: x[0])
        n = len(coins)
        res = 0
        # window ends at the end of coins[r]
        curr = 0
        l = 0
        for r in range(n):
            start, end, c = coins[r]
            curr += (end - start + 1) * c
            left = end - k + 1
            # segment l is fully outside -> remove it
            while coins[l][1] < left:
                curr -= (coins[l][1] - coins[l][0] + 1) * coins[l][2]
                l += 1
            # segment l is partly outside -> cut that part
            cut = max(0, left - coins[l][0]) * coins[l][2]
            res = max(res, curr - cut)
        # window starts at the start of coins[l]
        curr = 0
        r = n - 1
        for l in range(n - 1, -1, -1):
            start, end, c = coins[l]
            curr += (end - start + 1) * c
            right = start + k - 1
            while coins[r][0] > right:
                curr -= (coins[r][1] - coins[r][0] + 1) * coins[r][2]
                r -= 1
            cut = max(0, coins[r][1] - right) * coins[r][2]
            res = max(res, curr - cut)
        return res

        # tc: O(n log n)
        # sc: O(n)
