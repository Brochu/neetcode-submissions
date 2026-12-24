class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 1 1 2 8 48
        #   1 2 4 06
        prefix = [1] * len(nums)
        for i in range(len(nums) - 1):
            prefix[i+1] = prefix[i] * nums[i]

        c = 1
        for i in reversed(range(len(nums))):
            prefix[i] *= c
            c *= nums[i]

        return prefix