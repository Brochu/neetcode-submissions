class Solution:
    def isPalindrome(self, s: str) -> bool:
        lo = 0
        while (lo < len(s) and not s[lo].isalnum()):
            lo += 1
        hi = len(s) - 1
        while (hi > 0 and not s[hi].isalnum()):
            hi -= 1

        while (lo < hi):
            if (not s[lo].lower() == s[hi].lower()):
                break
            
            while (lo < len(s)):
                lo += 1
                if (s[lo].isalnum()):
                    break;

            while (hi > 0):
                hi -= 1
                if (s[hi].isalnum()):
                    break;

        return lo >= hi