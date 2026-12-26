from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        res = []
        for number, count in freq.items():
            if count % 2 == 1:
                res.append(number)
        return sorted(res)
        # tc: o(n + k log k), k = number of distinct bulbs
        # sc: o(k)
