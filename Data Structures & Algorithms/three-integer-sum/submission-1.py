class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        counts = Counter(nums)
        results = []

        for i in range(len(nums)):
            counts[nums[i]] -= 1
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)):
                counts[nums[j]] -= 1
                if j - 1 > i and nums[j] == nums[j-1]:
                    continue
                target = -(nums[i] + nums[j])
                if counts[target] > 0:
                    results.append([nums[i], nums[j], target])

            
            for j in range(i+1, len(nums)):
                counts[nums[j]] += 1

        return results