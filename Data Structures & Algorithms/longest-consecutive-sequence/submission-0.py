class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)

        max_seq = 0
        for n in nums:
            curr = n
            seq = 1
            while curr + 1 in s:
                curr += 1
                seq += 1
            
            max_seq = max(max_seq, seq)

        return max_seq