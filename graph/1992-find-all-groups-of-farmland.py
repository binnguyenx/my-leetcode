from collections import deque


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])
        # 0 - forested land
        # 1 - farmland
        # find groups - find top left / bottom right corner coordinate through bfs
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        # the first when bfs is the r1, c1
        # the r2 is max(r2, row)
        # the c2 is max(c2, col)
        res = []
        visited = set()

        def bfs(r1, c1):
            queue = deque([(r1, c1)])
            # mark
            visited.add((r1, c1))
            r2 = r1
            c2 = c1
            while queue:
                r, c = queue.popleft()
                r2 = max(r2, r)
                c2 = max(c2, c)
                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and land[nr][nc] == 1
                        and (nr, nc) not in visited
                    ):
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            return [r1, c1, r2, c2]

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1 and (r, c) not in visited:
                    res.append(bfs(r, c))
        return res
        # tc: o(mn)
        # sc: o(mn)
