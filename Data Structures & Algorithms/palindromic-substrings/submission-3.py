class Solution:
    def countSubstrings(self, s: str) -> int:
        self.pali = len(s)

        def getPali(left:int, right: int):
            while left > -1 and right < len(s) and s[left] == s[right]:
                self.pali += 1
                left  -= 1
                right += 1

        for i in range(len(s)):
            getPali(i - 1, i + 1) # odd
            getPali(i - 1, i) # even

        return self.pali
                