class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
          return False
        
        frequency = [0] * 26
        
        for i in range(len(s)):
          frequency[ord(s[i]) - ord('a')] += 1
          frequency[ord(t[i]) - ord('a')] -= 1
        
        for n in frequency:
          if n != 0:
            return False
        
        return True

        