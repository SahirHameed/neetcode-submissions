class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Dictionary to map frequency of letters in each string
        # to a list that matches the frequency

        anagrams = defaultdict(list)

        for s in strs:
            frequency = [0] * 26 # a-z
            for c in s:
                frequency[ord(c) - ord('a')] += 1
            anagrams[tuple(frequency)].append(s)
        return list(anagrams.values())