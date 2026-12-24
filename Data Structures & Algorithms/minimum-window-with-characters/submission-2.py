class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return ""

        ref = Counter(t)
        counts = defaultdict(int)
        l = 0
        r = l
        out = ""
        out_len = len(s)

        while l < len(s) or r < len(s):
            if all([counts[x] >= ref[x] for x in ref]):
                if (r - l) <= out_len:
                    out_len = (r - l)
                    out = s[l:r]
                counts[s[l]] -= 1
                l += 1
            elif r >= len(s):
                counts[s[l]] -= 1
                l += 1
            else:
                counts[s[r]] += 1
                r += 1
            # print("length = ", (r - l), s[l:r])
        
        return out