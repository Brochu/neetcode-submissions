class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out = []

        Q = []
        Q.append((target, []))

        while len(Q) > 0:
            [t, l] = Q.pop()
            if (t == 0):
                out.append(l[:])
                continue

            if (t < 0):
                continue

            #print(t, l)
            for n in nums:
                if len(l) == 0 or n >= l[-1]:
                    Q.append((t - n, l + [n]))
        
        return out