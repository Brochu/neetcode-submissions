class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
            
        seen = set(s[0])
        start = 0
        length = 1
        max_len = 1

        while (start + length) < len(s):
            i = start + length
            if s[i] not in seen:
                seen.add(s[i])
                length += 1
                max_len = max(max_len, length)
            else:
                start += 1
                length = 1
                seen = set(s[start])

        return max_len