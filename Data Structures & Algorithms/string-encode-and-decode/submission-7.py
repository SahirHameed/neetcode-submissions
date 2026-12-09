class Solution:

    def encode(self, strs: List[str]) -> str:
        # Hello,World
        # 6##Hello5#World
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        # Hello,World
        # 5#Hello5#World
        result = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            print(length)
            i = j + 1 + length
            word = s[j + 1:i]
            result.append(word)
        
        return result

