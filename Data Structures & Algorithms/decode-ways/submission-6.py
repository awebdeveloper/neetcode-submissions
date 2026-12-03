class Solution:
    def numDecodings(self, s: str) -> int:
        alphaHash = set(str(i) for i in range(1, 27))
        count = 0

        resultHash = {len(s): 1}

        for i in range(len(s)-1, -1, -1):
            count = 0
            if s[i] in alphaHash:
                count += resultHash[i+1]

            if i + 1 <= len(s) - 1 and s[i]+s[i+1] in alphaHash:
                count += resultHash[i+2]

            resultHash[i] = count

        return resultHash[0]