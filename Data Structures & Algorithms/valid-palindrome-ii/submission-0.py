class Solution:

    def alphaNum(self, c: str) -> bool:
        return (ord('A') <= ord(c) <= ord('Z')) or (ord('a') <= ord(c) <= ord('z')) or (ord('1') <= ord(c) <= ord('9'))
    
    def validPalindromeHelper(self, s, characterUsed):
        start = 0
        end = len(s) - 1
        while start < end:
            while start < end and not self.alphaNum(s[start]):
                start += 1
            while end > start and not self.alphaNum(s[end]):
                end -= 1
            if s[start].lower() != s[end].lower():
                if not characterUsed:
                    return self.validPalindromeHelper(s[start:end], True) or self.validPalindromeHelper(s[start + 1:end + 1], True)
                else:
                    return False
            else:
                start += 1
                end -= 1
        return True



    def validPalindrome(self, s: str) -> bool:
        return self.validPalindromeHelper(s, False)
        
        