from collections import deque


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # create graph
        n = len(s)
        graph = [[] for _ in range(n)]
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)
        # use visited to track
        visited = [False] * n
        result = list(s)
        # bfs
        for start in range(n):
            # base case
            if visited[start]:
                continue
            queue = deque([start])
            # indices to know what we want to fill
            indices = []
            visited[start] = True
            while queue:
                node = queue.popleft()
                indices.append(node)
                # checking all the neighbors
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        # mark and then append
                        visited[neighbor] = True
                        queue.append(neighbor)
            # done when we group into 1 group
            # sort it to fill from left to right, the smallest first
            indices.sort()
            # take out a character
            chars = []
            for i in indices:
                chars.append(s[i])
            chars.sort()
            # fill into the string
            for index, char in zip(indices, chars):
                result[index] = char
        return "".join(result)

        # Time: O(n log n + m)
        # Space: O(n + m)
