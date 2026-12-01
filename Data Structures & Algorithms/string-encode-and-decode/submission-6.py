class Solution:

    def encode(self, strs: List[str]) -> str:
        # 5#Hello5#World
        answer = ""
        for s in strs:
            answer += str(len(s)) + "#" + s
        return answer

    def decode(self, s: str) -> List[str]:
        # 5#Hello5#World
        i = 0
        answer = []

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            size = int(s[i:j])
            i = j + 1 + size
            word = s[j+1:i]
            answer.append(word)
        
        return answer
