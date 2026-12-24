class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        lo = 0
        max_freq = 0
        res = 0

        for hi, c in enumerate(s):
            counts[c] += 1
            max_freq = max(max_freq, counts[c])

            if (hi - lo + 1) - max_freq > k:
                counts[s[lo]] -= 1
                lo += 1
            
            res = max(res, (hi - lo + 1))

        return res