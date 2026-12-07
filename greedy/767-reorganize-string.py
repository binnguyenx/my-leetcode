from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        # use hash map to count the freq
        # imagine like the math
        # put the max freq first, and then the second freq take turn
        # after done first loop with odd index, move to even index and keep going
        hash_map = Counter(s)
        n = len(s)
        m = max(hash_map.values())
        if m > (n + 1) // 2:
            return ""
        # tuple (char, freq)
        sorted_freq = sorted(hash_map.items(), key=lambda x: x[1], reverse=True)
        res = [""] * n
        j = 0
        for i in range(0, n, 2):
            char = sorted_freq[j][0]
            res[i] = char
            hash_map[char] -= 1
            if hash_map[char] == 0:
                j += 1
        for i in range(1, n, 2):
            char = sorted_freq[j][0]
            res[i] = char
            hash_map[char] -= 1
            if hash_map[char] == 0:
                j += 1
        return "".join(res)

        # Time: O(n)
        # Space: O(n)
