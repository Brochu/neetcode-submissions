class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counters = []
        groups = []

        for word in strs:
            c = Counter(word)
            if c in counters:
                groups[counters.index(c)].append(word)
            else:
                groups.append([word])
                counters.append(c)

        return groups