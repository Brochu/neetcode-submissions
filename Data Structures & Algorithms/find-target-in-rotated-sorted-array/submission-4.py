class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1

        while lo < hi:
            mid = ((hi - lo)//2) + lo
            if (nums[mid] < nums[hi]):
                hi = mid
            else:
                lo = mid + 1

        #print(lo)
        if nums[lo] == target:
            return lo;
        if target > nums[len(nums)-1]:
            lo, hi = 0, lo - 1
        else:
            hi = len(nums) - 1

        #print(lo, hi)
        while lo < hi:
            mid = ((hi - lo)//2) + lo
            if nums[mid] == target:
                lo = mid
                break
                
            if (nums[mid] > target):
                hi = mid
            else:
                lo = mid + 1

        return lo if nums[lo] == target else -1