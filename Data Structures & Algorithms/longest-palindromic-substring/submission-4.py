class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.biggest = s[0]
        self.length = 1
    
        def isPali(s: list) -> str:
            return s == s[::-1]


        def checkPali(left:int, right:int):
            while (left > -1 and right < len(s)):
                if not isPali(s[left:right+1]):
                    break

                currentLength = right - left + 1

                if currentLength > self.length:
                    self.length  = currentLength
                    self.biggest = s[left:right+1]

                left  -= 1
                right += 1

        for i in range(0, len(s)):
            #odd 
            left  = i - 1
            right = i + 1
            checkPali(left, right)


            #even
            left  = i - 1
            right = i
            checkPali(left, right)
            
        return self.biggest

