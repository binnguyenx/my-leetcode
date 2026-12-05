class Solution:
    def resultingString(self, s: str) -> str:
        # stack to track
        stack = []
        for char in s:
            # condition to put find adjacent pairs
            if stack and abs(ord(stack[-1]) - ord(char)) in (1, 25):
                stack.pop()
                continue
            else:
                stack.append(char)
        return "".join(stack)

        # Time: O(n)
        # Space: O(n)
