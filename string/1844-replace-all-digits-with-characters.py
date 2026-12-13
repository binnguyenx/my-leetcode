class Solution:
    def replaceDigits(self, s: str) -> str:
        # c is character
        # x is digit
        # store index - character into a array
        alphabet = []
        for i in range(26):
            alphabet.append(chr(ord("a") + i))
        letter = list(s)

        def shift(char, dig):
            idx = alphabet.index(char)
            return alphabet[(idx + dig) % 26]

        for i in range(1, len(letter), 2):
            letter[i] = shift(letter[i - 1], int(letter[i]))
        return "".join(letter)
        # tc:o(n)
        # sc:o(n)
