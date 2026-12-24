class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lo = 0
        hi = len(heights) - 1
        result = min(heights[lo], heights[hi]) * (hi - lo)

        while lo < hi:
            if (heights[lo] < heights[hi]):
                lo += 1
            else:
                hi -= 1

            result = max(result, min(heights[lo], heights[hi]) * (hi - lo))
            # print("AFTER", lo, hi, result)

        return result