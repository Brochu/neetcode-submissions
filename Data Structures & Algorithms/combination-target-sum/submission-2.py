class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out = []

        Q = []
        Q.append((target, []))

        while len(Q) > 0:
            [t, l] = Q.pop(0)
            if (t == 0):
                ans = l[:]
                out.append(l[:])
                continue

            if (t < 0):
                continue

            #print(t, l)
            for n in nums:
                if len(l) == 0 or n >= l[-1]:
                    temp = l[:]
                    temp.append(n)
                    Q.append((t - n, temp))
        
        return out