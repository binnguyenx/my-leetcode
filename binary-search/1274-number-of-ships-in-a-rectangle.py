# """
# This is Sea's API interface.
# You should not implement it, or speculate about its implementation
# """
# class Sea:
#    def hasShips(self, topRight: 'Point', bottomLeft: 'Point') -> bool:
#
# class Point:
#     def __init__(self, x: int, y: int):
#         self.x = x
#         self.y = y


class Solution:
    def countShips(self, sea: "Sea", topRight: "Point", bottomLeft: "Point") -> int:
        def dfs(x1, y1, x2, y2):
            # Invalid rectangle
            if x1 > x2 or y1 > y2:
                return 0

            # No ships in this rectangle
            if not sea.hasShips(Point(x2, y2), Point(x1, y1)):
                return 0

            # Base case: only one coordinate
            if x1 == x2 and y1 == y2:
                return 1

            # Divide along the longer axis
            if x2 - x1 >= y2 - y1:
                mid = (x1 + x2) // 2

                left = dfs(x1, y1, mid, y2)
                right = dfs(mid + 1, y1, x2, y2)

                return left + right

            else:
                mid = (y1 + y2) // 2

                bottom = dfs(x1, y1, x2, mid)
                top = dfs(x1, mid + 1, x2, y2)

                return bottom + top

        return dfs(
            bottomLeft.x,
            bottomLeft.y,
            topRight.x,
            topRight.y,
        )

        # Time: O(n log k)
        # Space: O(k)
