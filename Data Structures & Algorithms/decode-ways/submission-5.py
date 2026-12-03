class Solution:
    def numDecodings(self, s: str) -> int:
        alphaHash = set(str(i) for i in range(1, 27))
        futureHash = {}

        def decodedHash(left: int):
            if left == len(s):
                return 1

            if left in futureHash:
                return futureHash[left]

            group = 0

            # Decode one character
            if s[left] in alphaHash:
                group += decodedHash(left + 1)

            # Decode two characters
            if left + 1 < len(s) and s[left:left + 2] in alphaHash:
                group += decodedHash(left + 2)

            futureHash[left] = group
            return group

        return decodedHash(0)